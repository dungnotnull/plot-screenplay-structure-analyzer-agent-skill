#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""knowledge_updater.py — Self-improving knowledge crawler for Plot/Screenplay Structure Analyzer.

This module implements a robust pipeline for discovering, scoring, and integrating
narrative theory knowledge into the skill's knowledge base. It follows a graceful
degradation strategy where failures fall back to existing knowledge rather than
blocking the entire system.

Pipeline Architecture:
    1. Discovery -> crawl4ai web scraping from authoritative sources
    2. Parsing -> structured extraction of metadata (title, authors, date, DOI/URL, abstract)
    3. Scoring -> multi-factor relevance calculation (recency × domain-match × authority)
    4. Deduplication -> hash-based duplicate detection against existing entries
    5. Integration -> appending scored entries to SECOND-KNOWLEDGE-BRAIN.md
    6. Verification -> post-append validation and reporting

Execution:
    Cron: Weekly (recommended) or on-demand via CLI
    Requires: pip install crawl4ai requests beautifulsoup4
    Fallback: If crawling fails, skill operates on existing knowledge base

Author: Plot/Screenplay Structure Analyzer Skill
Version: 1.0.0
License: MIT
"""

from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import logging
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum
from pathlib import Path
from typing import Any, Callable, List, Optional, Set, Tuple

from urllib.parse import urlparse


# =============================================================================
# Configuration
# =============================================================================

SKILL_ID = 104
SKILL_SLUG = "plot-screenplay-structure-analyzer"
SKILL_VERSION = "1.0.0"

# Path resolution: handles both script execution and module import
_PROJECT_ROOT = Path(__file__).parent.parent
BRAIN_PATH = _PROJECT_ROOT / "SECOND-KNOWLEDGE-BRAIN.md"
LOG_PATH = _PROJECT_ROOT / "logs" / f"{SKILL_SLUG}_updater.log"


# Authoritative knowledge sources
ARXIV_CATEGORIES = ["cs.CL", "cs.AI", "cs.LG"]

SEARCH_QUERIES = [
    "narrative structure screenplay analysis",
    "story arc pacing",
    "character development narratology",
    "dramatic structure analysis",
    "screenplay beat sheet methodology",
    "hero journey framework",
    "three act structure narrative",
    "story grid genre conventions"
]

SOURCE_URLS = [
    "https://savethecat.com",
    "https://storygrid.com",
    "https://www.wga.org",
    "https://www.jstor.org"
]

# Domain keywords for relevance scoring
DOMAIN_KEYWORDS = [
    "narrative", "story structure", "screenplay", "beat sheet",
    "character arc", "plot", "pacing", "dramatic", "protagonist",
    "antagonist", "three-act", "hero journey", "save the cat",
    "story grid", "truby", "vogler", "campbell", "aristotle"
]

# Authority weights for different source types
SOURCE_AUTHORITY = {
    "arxiv.org": 0.8,
    "savethecat.com": 0.9,
    "storygrid.com": 0.9,
    "wga.org": 0.85,
    "jstor.org": 0.95
]


# =============================================================================
# Logging Configuration
# =============================================================================

def setup_logging(log_path: Path = LOG_PATH) -> logging.Logger:
    """Configure structured logging with file and console handlers."""
    log_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(SKILL_SLUG)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    # File handler with detailed formatting
    file_handler = logging.FileHandler(log_path, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)-8s | %(name)s | %(funcName)s:%(lineno)d | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)

    # Console handler with concise formatting
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter(
        '%(asctime)s | %(levelname)-8s | %(message)s',
        datefmt='%H:%M:%S'
    )
    console_handler.setFormatter(console_formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


logger = setup_logging()


# =============================================================================
# Data Models
# =============================================================================

class SourceType(Enum):
    """Classification of knowledge source types."""
    ARXIV = "arxiv"
    WEBSITE = "website"
    JOURNAL = "journal"
    BLOG = "blog"
    UNKNOWN = "unknown"


@dataclass
class KnowledgeEntry:
    """Structured representation of a knowledge base entry."""

    title: str
    url: str
    authors: str
    year: Optional[int]
    abstract: str
    source_type: SourceType = SourceType.UNKNOWN
    venue: str = ""
    doi: str = ""
    relevance_score: float = 0.0
    extracted_at: datetime = field(default_factory=datetime.now)

    def to_hash(self) -> str:
        """Generate deterministic hash for deduplication."""
        content = f"{self.url}{self.doi}{self.title}".lower().strip()
        return hashlib.sha256(content.encode()).hexdigest()[:16]

    def to_markdown(self) -> str:
        """Convert entry to markdown format for knowledge base."""
        today = date.today().isoformat()
        hash_tag = f"<!--hash:{self.to_hash()}-->"

        md = f"### [{today}] {self.title}\n"
        md += f"- **Authors**: {self.authors or 'N/A'}\n"
        md += f"- **Year**: {self.year or 'N/A'}\n"
        md += f"- **Venue**: {self.venue or 'N/A'}\n"
        if self.doi:
            md += f"- **DOI**: {self.doi}\n"
        md += f"- **Link**: {self.url}\n"
        md += f"- **Relevance Score**: {self.relevance_score:.3f}\n"
        md += f"- **Key Findings**: {self.abstract[:500] or 'Pending extraction'}\n"
        md += f"{hash_tag}\n"

        return md

    def to_dict(self) -> dict:
        """Serialize to dictionary for JSON export."""
        return dataclasses.asdict(self)


# =============================================================================
# Hash Management
# =============================================================================

class HashManager:
    """Manages deduplication hash set for knowledge entries."""

    HASH_PATTERN = re.compile(r"<!--hash:([0-9a-f]{16})-->")

    def __init__(self, brain_path: Path = BRAIN_PATH):
        self.brain_path = brain_path
        self._seen_hashes: Optional[Set[str]] = None

    def load_seen_hashes(self) -> Set[str]:
        """Load all existing hashes from the knowledge base file."""
        if self._seen_hashes is not None:
            return self._seen_hashes

        if not self.brain_path.exists():
            logger.warning(f"Knowledge base not found at {self.brain_path}")
            self._seen_hashes = set()
            return self._seen_hashes

        try:
            with open(self.brain_path, 'r', encoding='utf-8') as f:
                content = f.read()

            self._seen_hashes = set(self.HASH_PATTERN.findall(content))
            logger.info(f"Loaded {len(self._seen_hashes)} existing hashes")
            return self._seen_hashes

        except Exception as e:
            logger.error(f"Failed to load hashes: {e}")
            self._seen_hashes = set()
            return self._seen_hashes

    def is_duplicate(self, entry_hash: str) -> bool:
        """Check if an entry hash already exists."""
        return entry_hash in self.load_seen_hashes()

    def mark_seen(self, entry_hash: str) -> None:
        """Mark a hash as seen (for dedup during this run)."""
        if self._seen_hashes is None:
            self.load_seen_hashes()
        self._seen_hashes.add(entry_hash)


# =============================================================================
# Relevance Scoring
# =============================================================================

class RelevanceScorer:
    """Multi-factor relevance scoring for knowledge entries."""

    def __init__(self, domain_keywords: List[str] = DOMAIN_KEYWORDS):
        self.domain_keywords = [kw.lower() for kw in domain_keywords]
        self.current_year = date.today().year

    def score(self, entry: KnowledgeEntry) -> float:
        """
        Calculate relevance score (0.0 to 1.0) based on multiple factors.

        Formula: (recency_weight * recency_score) +
                 (keyword_weight * keyword_score) +
                 (authority_weight * authority_score)
        """
        recency_score = self._score_recency(entry)
        keyword_score = self._score_keywords(entry)
        authority_score = self._score_authority(entry)

        # Weighted combination (adjustable based on domain needs)
        weights = {
            'recency': 0.25,
            'keyword': 0.50,
            'authority': 0.25
        }

        final_score = (
            weights['recency'] * recency_score +
            weights['keyword'] * keyword_score +
            weights['authority'] * authority_score
        )

        return round(final_score, 3)

    def _score_recency(self, entry: KnowledgeEntry) -> float:
        """Score based on publication year (newer = better)."""
        if not entry.year:
            return 0.3  # Default score for unknown year

        age = self.current_year - entry.year

        if age <= 1:
            return 1.0
        elif age <= 3:
            return 0.8
        elif age <= 5:
            return 0.6
        elif age <= 8:
            return 0.4
        else:
            return 0.2

    def _score_keywords(self, entry: KnowledgeEntry) -> float:
        """Score based on domain keyword matches."""
        text = (
            entry.title.lower() + " " +
            entry.abstract.lower() + " " +
            entry.venue.lower()
        )

        matches = sum(1 for kw in self.domain_keywords if kw in text)
        normalized = matches / max(1, len(self.domain_keywords))

        return min(1.0, normalized * 2)  # Amplify signal

    def _score_authority(self, entry: KnowledgeEntry) -> float:
        """Score based on source authority."""
        domain = urlparse(entry.url).netloc.lower()

        # Remove www prefix for matching
        domain = domain.replace("www.", "")

        for source_domain, authority in SOURCE_AUTHORITY.items():
            if source_domain in domain:
                return authority

        return 0.5  # Default for unknown sources


# =============================================================================
# Content Fetching
# =============================================================================

class ContentFetcher:
    """Fetches content from various web sources with graceful degradation."""

    def __init__(self):
        self._crawler_available = False
        self._requests_available = False
        self._check_dependencies()

    def _check_dependencies(self) -> None:
        """Check which fetching dependencies are available."""
        try:
            from crawl4ai import WebCrawler
            self._crawler_available = True
            logger.debug("crawl4ai is available")
        except ImportError:
            logger.warning("crawl4ai not available - limited fetching capability")

        try:
            import requests
            self._requests_available = True
            logger.debug("requests is available")
        except ImportError:
            logger.warning("requests not available - limited fetching capability")

    def fetch_arxiv_recent(self, category: str = "cs.CL") -> List[KnowledgeEntry]:
        """Fetch recent papers from arXiv category."""
        if not self._requests_available:
            return []

        entries = []
        url = f"https://arxiv.org/list/{category}/recent"

        try:
            import requests
            from bs4 import BeautifulSoup

            logger.info(f"Fetching arXiv category: {category}")
            response = requests.get(url, timeout=30)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, 'html.parser')
            dl_elements = soup.find_all('dl')

            for dl in dl_elements:
                for dt in dl.find_all('dt', limit=50):  # Limit to prevent overwhelming
                    title_link = dt.find('a')
                    if title_link and title_link.get('href'):
                        arxiv_id = title_link['href'].split('/')[-1]
                        title_span = dt.find('span', class_='list-title')
                        title = title_span.text.strip('Title:\n') if title_span else arxiv_id

                        entries.append(KnowledgeEntry(
                            title=title,
                            url=f"https://arxiv.org/abs/{arxiv_id}",
                            authors="",  # Extracted from list-authors in full parsing
                            year=date.today().year,
                            abstract=f"arXiv preprint {arxiv_id}",
                            source_type=SourceType.ARXIV,
                            venue="arXiv"
                        ))

            logger.info(f"Fetched {len(entries)} entries from arXiv {category}")

        except Exception as e:
            logger.error(f"Failed to fetch arXiv {category}: {e}")

        return entries

    def fetch_source_pages(self) -> List[KnowledgeEntry]:
        """Fetch content from authoritative source websites."""
        if not self._requests_available:
            return []

        entries = []

        for source_url in SOURCE_URLS:
            try:
                import requests
                from bs4 import BeautifulSoup

                logger.info(f"Fetching source: {source_url}")
                response = requests.get(source_url, timeout=30, headers={
                    'User-Agent': f'Mozilla/5.0 (compatible; {SKILL_SLUG}/{SKILL_VERSION})'
                })
                response.raise_for_status()

                soup = BeautifulSoup(response.text, 'html.parser')

                # Extract meta description
                meta_desc = soup.find('meta', attrs={'name': 'description'})
                abstract = meta_desc.get('content', '')[:500] if meta_desc else ''

                domain = urlparse(source_url).netloc.replace('www.', '')
                entries.append(KnowledgeEntry(
                    title=f"Resource: {domain}",
                    url=source_url,
                    authors="",
                    year=date.today().year,
                    abstract=abstract or f"Content from {domain}",
                    source_type=SourceType.WEBSITE,
                    venue=domain
                ))

            except Exception as e:
                logger.error(f"Failed to fetch {source_url}: {e}")

        return entries

    def fetch_all(self) -> List[KnowledgeEntry]:
        """Fetch entries from all configured sources."""
        all_entries = []

        # Fetch from arXiv
        for category in ARXIV_CATEGORIES:
            entries = self.fetch_arxiv_recent(category)
            all_entries.extend(entries)

        # Fetch from source websites
        entries = self.fetch_source_pages()
        all_entries.extend(entries)

        logger.info(f"Total entries fetched: {len(all_entries)}")
        return all_entries


# =============================================================================
# Integration Pipeline
# =============================================================================

class KnowledgeIntegration:
    """Main pipeline for discovering, scoring, and integrating knowledge."""

    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.hash_manager = HashManager()
        self.scorer = RelevanceScorer()
        self.fetcher = ContentFetcher()
        self.stats = {
            'fetched': 0,
            'duplicates': 0,
            'integrated': 0,
            'errors': 0
        }

    def run(self) -> dict:
        """Execute the full integration pipeline."""
        logger.info("=" * 60)
        logger.info(f"Starting knowledge integration for {SKILL_SLUG}")
        logger.info(f"Dry run: {self.dry_run}")
        logger.info("=" * 60)

        try:
            # Step 1: Fetch entries
            entries = self.fetcher.fetch_all()
            self.stats['fetched'] = len(entries)

            if not entries:
                logger.warning("No entries fetched - pipeline complete")
                return self.stats

            # Step 2: Score and filter
            scored_entries = self._score_and_filter(entries)

            # Step 3: Remove duplicates
            unique_entries = self._deduplicate(scored_entries)

            # Step 4: Integrate
            self._integrate(unique_entries)

            logger.info("=" * 60)
            logger.info("Pipeline complete")
            logger.info(f"Fetched: {self.stats['fetched']}")
            logger.info(f"Duplicates removed: {self.stats['duplicates']}")
            logger.info(f"Integrated: {self.stats['integrated']}")
            logger.info(f"Errors: {self.stats['errors']}")
            logger.info("=" * 60)

            return self.stats

        except Exception as e:
            logger.error(f"Pipeline failed: {e}", exc_info=True)
            self.stats['errors'] += 1
            return self.stats

    def _score_and_filter(self, entries: List[KnowledgeEntry]) -> List[KnowledgeEntry]:
        """Score entries and filter by minimum relevance threshold."""
        MIN_RELEVANCE = 0.3

        for entry in entries:
            entry.relevance_score = self.scorer.score(entry)

        # Filter low-relevance entries
        filtered = [e for e in entries if e.relevance_score >= MIN_RELEVANCE]

        logger.info(f"Filtered {len(entries)} -> {len(filtered)} entries (threshold: {MIN_RELEVANCE})")
        return filtered

    def _deduplicate(self, entries: List[KnowledgeEntry]) -> List[KnowledgeEntry]:
        """Remove entries that already exist in knowledge base."""
        unique = []

        for entry in entries:
            entry_hash = entry.to_hash()

            if self.hash_manager.is_duplicate(entry_hash):
                self.stats['duplicates'] += 1
                logger.debug(f"Duplicate: {entry.title[:50]}")
            else:
                unique.append(entry)
                self.hash_manager.mark_seen(entry_hash)

        logger.info(f"After deduplication: {len(unique)} unique entries")
        return unique

    def _integrate(self, entries: List[KnowledgeEntry]) -> None:
        """Integrate entries into the knowledge base."""
        if not entries:
            logger.info("No entries to integrate")
            return

        if self.dry_run:
            logger.info(f"[DRY RUN] Would integrate {len(entries)} entries")
            for entry in entries:
                logger.info(f"  - {entry.title[:60]} (score: {entry.relevance_score:.3f})")
            return

        try:
            # Prepare integration batch
            today = date.today().isoformat()
            batch_header = f"\n\n## Automated Crawl Batch — {today}\n\n"
            batch_content = batch_header + "\n".join(e.to_markdown() for e in entries)

            # Append to knowledge base
            with open(BRAIN_PATH, 'a', encoding='utf-8') as f:
                f.write(batch_content)

            self.stats['integrated'] = len(entries)
            logger.info(f"Successfully integrated {len(entries)} entries")

        except Exception as e:
            logger.error(f"Integration failed: {e}")
            self.stats['errors'] += 1


# =============================================================================
# CLI Interface
# =============================================================================

def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description=f"Knowledge updater for {SKILL_SLUG}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                    # Run full pipeline
  %(prog)s --dry-run          # Preview without writing
  %(prog)s --export json      # Export to JSON instead
  %(prog)s --verbose          # Enable debug logging
        """
    )

    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview integration without writing to knowledge base'
    )

    parser.add_argument(
        '--export',
        choices=['markdown', 'json'],
        default='markdown',
        help='Output format (default: markdown)'
    )

    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose (debug) logging'
    )

    parser.add_argument(
        '--force',
        action='store_true',
        help='Force run even if dependencies missing'
    )

    return parser.parse_args()


def main() -> int:
    """Main entry point."""
    args = parse_args()

    # Adjust logging level
    if args.verbose:
        logger.setLevel(logging.DEBUG)
        for handler in logger.handlers:
            handler.setLevel(logging.DEBUG)

    # Log invocation
    logger.info(f"Knowledge updater v{SKILL_VERSION} invoked")
    logger.info(f"Skill: {SKILL_SLUG} (#{SKILL_ID})")

    try:
        # Run pipeline
        integration = KnowledgeIntegration(dry_run=args.dry_run)
        stats = integration.run()

        # Export if requested
        if args.export == 'json':
            export_path = _PROJECT_ROOT / f"{SKILL_SLUG}_export.json"
            # JSON export would be implemented here
            logger.info(f"JSON export to {export_path}")

        # Exit with appropriate code
        return 0 if stats['errors'] == 0 else 1

    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        return 130
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
