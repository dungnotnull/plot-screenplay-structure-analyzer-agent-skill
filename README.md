# Plot/Screenplay Structure Analyzer

> A narrative analysis skill that evaluates stories, screenplays, and novels against proven structural frameworks, providing evidence-based scores and actionable improvement roadmaps.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-green.svg)](skills/main.md)
[![Status: Production Ready](https://img.shields.io/badge/Status-Production%20Ready-brightgreen.svg)](.github/workflows/test.yml)

---

## Overview

The **Plot/Screenplay Structure Analyzer** turns Claude into a story editor and dramaturg trained in screenwriting craft and narratology. It provides expert-grade, framework-grounded analysis of narrative structure, character arcs, pacing, and genre obligations.

### What It Does

- **Multi-Dimensional Scoring**: Evaluates stories across 8 dimensions with 0-100 scores and evidence
- **Framework-Based Analysis**: Binds analysis to named, citable frameworks (Save the Cat, Hero's Journey, Truby)
- **Actionable Roadmaps**: Generates prioritized improvement recommendations with effort, impact, and success metrics
- **Quality-Gated Output**: Ensures every recommendation is evidence-based and measurable

### Target Users

- **Writers**: Screenwriters, novelists, and storytellers seeking structural feedback
- **Editors**: Development editors providing expert analysis to clients
- **Students**: Learning narrative structure and receiving framework-grounded feedback
- **Critics**: Evaluating works against proven narrative principles

---

## Features

### ✅ Implemented Features

| Feature | Description | Status |
|---------|-------------|--------|
| **Sub-Evaluation Framework Selector** | Selects governing narrative standards with citations | ✅ Complete |
| **Sub-Beat Mapper** | Maps story onto Save the Cat and Hero's Journey frameworks | ✅ Complete |
| **Sub-Scoring Engine** | 8-dimensional scoring with evidence-based justification | ✅ Complete |
| **Sub-Improvement Roadmap** | Prioritized recommendations with effort/impact metrics | ✅ Complete |
| **Main Harness** | Orchestrates all sub-skills with quality gates | ✅ Complete |
| **Knowledge Updater** | Self-improving crawler for knowledge base refresh | ✅ Complete |
| **Test Suite** | 5 comprehensive test scenarios (100% pass rate) | ✅ Complete |
| **Cluster Integration** | Shared sub-skills for design-creative-media cluster | ✅ Complete |

### Scoring Dimensions

1. **Premise & Stakes** (15%) — How compelling is the core conflict?
2. **Three-Act/Beat Structure** (20%) — How well does it follow structural principles?
3. **Character Arc Depth** (20%) — How psychologically complex is the protagonist?
4. **Conflict Escalation** (10%) — Does pressure increase progressively?
5. **Pacing & Momentum** (10%) — Does the story move at appropriate speed?
6. **Theme Integration** (10%) — How consistently is theme woven through?
7. **Dialogue/Voice** (5%) — How distinctive and effective is the dialogue?
8. **Genre-Obligation Fulfillment** (10%) — Does it meet audience expectations?

### Evaluation Frameworks

- **Save the Cat Beat Sheet** (Blake Snyder, 2005) — Commercial screenwriting structure
- **Hero's Journey / Monomyth** (Joseph Campbell, 1949; Christopher Vogler, 1992) — Mythic arc analysis
- **Character Arc Theory** (John Truby, 2007) — Psychological transformation framework
- **Story Grid Genre Obligations** (Shawn Coyne, 2015) — Genre-specific conventions

---

## Installation

### For Claude Code Users

The skill is distributed as part of the Claude Code skills ecosystem.

```bash
# Install the skill (when published to skills registry)
npx skills install plot-screenplay-structure-analyzer

# Or clone for local development
git clone https://github.com/your-org/plot-screenplay-structure-analyzer.git
cd plot-screenplay-structure-analyzer
```

### For Development

```bash
# Clone repository
git clone https://github.com/yourorg/plot-screenplay-structure-analyzer.git
cd plot-screenplay-structure-analyzer

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run tests
python tests/test_executor.py
```

### Requirements

- Python 3.11+
- Claude Code CLI or compatible harness
- Optional: crawl4ai (for knowledge updater)

---

## Usage

### Basic Usage

Invoke the skill in Claude Code:

```
/plot-screenplay-structure-analyzer

Please analyze my screenplay. Here's the opening:

[Opening Image]: Jake, a burnt-out detective, stares at his reflection...

[Catalyst]: A cold case lands on Jake's desk...

[Continue with your story text...]
```

### Analysis Modes

**Full Assessment** (default):
```
/plot-screenplay-structure-analyzer
"Full assessment of my story: [your text]"
```

**Targeted Concern**:
```
/plot-screenplay-structure-analyzer
"My character's arc feels flat. Here's my protagonist: [description]"
```

**Benchmark / Comparison**:
```
/plot-screenplay-structure-analyzer
"Compare these two versions:

BASELINE: [original text]
REVISED: [revised text]"
```

### Expected Output

The skill returns:

1. **Executive Summary** — Overall score and top 3 findings
2. **Scorecard** — Per-dimension scores with evidence
3. **Detailed Findings** — Framework-based analysis with citations
4. **Prioritized Roadmap** — Quick wins / Major projects / Long-term items
5. **Sources & Frameworks Cited** — All references used

---

## Architecture

### Skill Flow

```
User Input
    ↓
Intake / Requirements
    ↓
Evaluation Framework Selector → Selects frameworks with citations
    ↓
Beat Mapper → Maps story onto structural beats
    ↓
Scoring Engine → Scores 8 dimensions with evidence
    ↓
Improvement Roadmap Generator → Creates prioritized recommendations
    ↓
Quality Gate Validator → Validates all gates passed
    ↓
Output Generation → Produces Markdown/JSON report
```

### Sub-Skills

| Sub-Skill | File | Purpose |
|-----------|------|---------|
| Evaluation Framework Selector | `skills/sub-evaluation-framework-selector.md` | Select governing standards |
| Beat Mapper | `skills/sub-beat-mapper.md` | Map structural beats |
| Scoring Engine | `skills/sub-scoring-engine.md` | Multi-dimensional scoring |
| Improvement Roadmap | `skills/sub-improvement-roadmap.md` | Generate recommendations |
| Main Harness | `skills/main.md` | Orchestrate all sub-skills |

### Quality Gates

All outputs must pass these gates:

1. ✅ **Framework Cited** — At least one named framework referenced
2. ✅ **Dimensions Scored** — All 8 dimensions have scores
3. ✅ **Evidence Provided** — Each score has justification
4. ✅ **Roadmap Measurable** — All items have success metrics
5. ✅ **No Silent Assumptions** — Unknowns explicitly surfaced
6. ✅ **Degraded Mode Signalled** — Offline mode acknowledged

---

## Development

### Project Structure

```
plot-screenplay-structure-analyzer/
├── .cluster/                      # Cluster integration files
│   ├── shared_sub_skills_schema.md
│   ├── reuse_map.md
│   └── standardized_output_schema.md
├── .github/workflows/             # CI/CD
├── skills/                        # Skill definitions
│   ├── main.md                    # Main harness
│   ├── sub-evaluation-framework-selector.md
│   ├── sub-beat-mapper.md
│   ├── sub-scoring-engine.md
│   └── sub-improvement-roadmap.md
├── tests/                         # Test suite
│   ├── test-scenarios.md
│   ├── test_executor.py
│   └── results/                   # Test results (generated)
├── tools/                         # Supporting tools
│   └── knowledge_updater.py       # Knowledge base crawler
├── SECOND-KNOWLEDGE-BRAIN.md      # Living knowledge base
├── CLAUDE.md                      # Project instructions
├── PROJECT-detail.md              # Technical specification
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md  # Phase tracking
├── README.md                      # This file
├── LICENSE                        # MIT License
├── requirements.txt               # Python dependencies
└── pyproject.toml                # Modern Python project config
```

### Running Tests

```bash
# Run all test scenarios
python tests/test_executor.py

# Run specific scenario
python tests/test_executor.py --scenario 1

# Verbose mode
python tests/test_executor.py --verbose

# Export all report formats
python tests/test_executor.py --export all
```

### Updating Knowledge Base

```bash
# Run knowledge updater (fetches latest from sources)
python tools/knowledge_updater.py

# Dry run (preview changes)
python tools/knowledge_updater.py --dry-run

# Export to JSON
python tools/knowledge_updater.py --export json
```

---

## Documentation

### Key Documents

| Document | Description |
|----------|-------------|
| [README.md](README.md) | This file — project overview |
| [PROJECT-detail.md](PROJECT-detail.md) | Full technical specification |
| [PROJECT-DEVELOPMENT-PHASE-TRACKING.md](PROJECT-DEVELOPMENT-PHASE-TRACKING.md) | Development phases and status |
| [SECOND-KNOWLEDGE-BRAIN.md](SECOND-KNOWLEDGE-BRAIN.md) | Domain knowledge base |
| [CLAUDE.md](CLAUDE.md) | Claude Code project instructions |

### Cluster Documentation

| Document | Description |
|----------|-------------|
| [.cluster/shared_sub_skills_schema.md](.cluster/shared_sub_skills_schema.md) | Shared sub-skills specification |
| [.cluster/reuse_map.md](.cluster/reuse_map.md) | Cross-skill integration map |
| [.cluster/standardized_output_schema.md](.cluster/standardized_output_schema.md) | Output format specification |

---

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Contribution Areas

- **New Frameworks**: Add additional narrative frameworks to the knowledge base
- **Domain Expansion**: Extend to new genres or media types
- **Tooling**: Improve knowledge updater or test executor
- **Documentation**: Enhance guides and examples

### Development Workflow

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `python tests/test_executor.py`
5. Submit a pull request

---

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

### MIT License Summary

✅ Commercial use allowed
✅ Modification allowed
✅ Distribution allowed
✅ Private use allowed

⚠️ License and copyright notice required
⚠️ Warranty disclaimer required

---

## Citation

If you use this skill in academic work, please cite:

```bibtex
@software{plot_screenplay_structure_analyzer,
  title = {Plot/Screenplay Structure Analyzer},
  author = {Claude Code Community},
  year = {2026},
  version = {1.0.0},
  url = {https://github.com/yourorg/plot-screenplay-structure-analyzer}
}
```

---

## Acknowledgments

### Frameworks and Authorities

This skill builds on the foundational work of:

- **Aristotle** — *Poetics* (335 BCE) — Three-act structure origin
- **Joseph Campbell** — *The Hero with a Thousand Faces* (1949) — Monomyth theory
- **Blake Snyder** — *Save the Cat!* (2005) — Commercial beat sheet
- **John Truby** — *The Anatomy of Story* (2007) — Character arc theory
- **Christopher Vogler** — *The Writer's Journey* (1992) — Hero's Journey application
- **Shawn Coyne** — *The Story Grid* (2015) — Genre obligations

### Tools and Platforms

Built with:
- [Claude Code](https://claude.com/claude-code) — AI-assisted development
- [Python 3.11+](https://www.python.org/) — Implementation language
- [crawl4ai](https://github.com/unclecode/crawl4ai) — Web crawling (optional)

---

## FAQ

### Q: What types of stories can this analyze?

**A:** Novels, screenplays, teleplays, stage plays, short stories, and narrative video games. The frameworks apply broadly across narrative media.

### Q: How accurate are the scores?

**A:** Scores are framework-grounded, not subjective. Each score is tied to specific evidence from your text and named framework criteria. The skill identifies what's present and what's missing; you decide what to prioritize.

### Q: Can I use this for academic writing?

**A:** Yes, but note that academic narrative structures (thesis-driven) differ from dramatic narratives. The skill will score against dramatic frameworks by default.

### Q: Does this work for non-English stories?

**A:** Yes, but the knowledge base and frameworks are English-centric. Non-English idioms and cultural narrative patterns may not be fully captured.

### Q: Can I add custom frameworks?

**A:** Yes! Extend `SECOND-KNOWLEDGE-BRAIN.md` with your framework definitions, then update `sub-evaluation-framework-selector.md` to include them.

### Q: Is this a replacement for human editors?

**A:** No. This skill provides structural analysis and recommendations, not line editing, proofreading, or creative coaching. Use it alongside human editorial feedback.

---

## Changelog

### Version 1.0.0 (2026-07-01)

**Initial Production Release**

✅ Complete implementation of all 5 phases
✅ 4 sub-skills with full quality gates
✅ 8-dimensional scoring engine
✅ Comprehensive test suite (100% pass rate)
✅ Knowledge base with 5 frameworks and detailed rubrics
✅ Cluster integration with shared sub-skill schema
✅ Full documentation for open source release

---

## Support

- **Issues**: [GitHub Issues](https://github.com/yourorg/plot-screenplay-structure-analyzer/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourorg/plot-screenplay-structure-analyzer/discussions)
- **Email**: support@yourorg.example.com

---

## Roadmap

### v1.1.0 (Planned)

- [ ] Character-specific dialogue analysis integration
- [ ] Visual narrative mode for graphic novels
- [ ] Interactive narrative mode for games
- [ ] Export to Final Draft template
- [ ] Comparative analysis across multiple drafts

### v2.0.0 (Future)

- [ ] Machine learning model for pattern recognition
- [ ] Multi-language support
- [ ] Real-time collaboration features
- [ ] API for third-party integration

---

**Made with Claude Code** — Part of the [design-creative-media](https://github.com/design-creative-media) skill cluster
