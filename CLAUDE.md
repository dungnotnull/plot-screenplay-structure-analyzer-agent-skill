# CLAUDE.md — Plot/Screenplay Structure Analyzer (novel/film)

**Skill name:** `plot-screenplay-structure-analyzer`
**Tagline:** Analyze narrative structure, character arc, and pacing of a story or screenplay.
**Source idea:** #104 (cluster: `design-creative-media`)
**Current phase:** Phase 4 — Testing & Validation (initial build complete)

## Problem This Skill Solves
Writers struggle to diagnose why a story drags or a character feels flat. They need a structural analysis against proven narrative frameworks with targeted fixes.

## Harness Flow Summary
1. **sub-evaluation-framework-selector** → Bind the audit to named, citable technical standards so findings are defensible.
2. **sub-beat-mapper** → Locate each structural beat in the actual text so structural gaps are concrete, not vague.
3. **sub-scoring-engine** → Produce a transparent, dimension-by-dimension score (0-100 or band) with evidence for every sub-score.
4. **sub-improvement-roadmap** → Convert weaknesses into a sequenced, effort/impact-ranked action plan the user can execute.
5. **main (synthesis)** → assemble the scored deliverable + prioritized roadmap and run final quality gates.

## Gates
No safety/compliance gate applies to this cluster; standard quality gates still apply.

## Sub-skills
- `skills/sub-evaluation-framework-selector.md` — Select the governing narrative-craft standards/heuristics for this evaluation.
- `skills/sub-beat-mapper.md` — Map the story onto a named beat sheet and flag missing/weak beats.
- `skills/sub-scoring-engine.md` — Multi-dimensional scoring of the story against the selected framework.
- `skills/sub-improvement-roadmap.md` — Prioritized improvement roadmap for the story with effort/impact.

## Tools Required
WebSearch, WebFetch, Read, Write, Bash

## Knowledge Sources
- [Save the Cat](https://savethecat.com)
- [The Story Grid](https://storygrid.com)
- [Writers Guild resources](https://www.wga.org)
- [Poetics / narratology references](https://www.jstor.org)

ArXiv / research categories crawled: cs.CL

## Supporting Tools
- `tools/knowledge_updater.py` — crawl4ai pipeline that refreshes `SECOND-KNOWLEDGE-BRAIN.md` weekly from the sources above.

## Active Development Tasks
- [x] Scaffold deliverables and sub-skills
- [x] Define scoring dimensions against named frameworks
- [ ] Expand `SECOND-KNOWLEDGE-BRAIN.md` with first crawl batch
- [ ] Add 3 more adversarial test scenarios
- [ ] Wire shared cluster sub-skills for reuse

## Reference Docs
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — living domain knowledge base
