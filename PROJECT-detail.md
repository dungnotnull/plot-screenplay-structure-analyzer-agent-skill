# PROJECT-detail.md — Plot/Screenplay Structure Analyzer (novel/film)

## Executive Summary
`plot-screenplay-structure-analyzer` turns Claude into a story editor and dramaturg trained in screenwriting craft and narratology. It runs a research-first harness that intakes the user's case, binds it to named world-renowned frameworks, scores it on 8 dimensions, and returns a prioritized improvement roadmap with effort/impact. The skill is self-improving: `tools/knowledge_updater.py` continuously refreshes its knowledge base from authoritative sources.

## Problem Statement
Writers struggle to diagnose why a story drags or a character feels flat. They need a structural analysis against proven narrative frameworks with targeted fixes.

## Target Users & Use Cases
- Primary: practitioners and non-experts who need an expert-grade, evidence-based assessment of their plot/screenplay structure analyzer (novel/film) artifact.
- Trigger examples:
  - User says: "Full assessment" → skill score every dimension with evidence, highlight premise & stakes and three-act/beat structure findings, deliver a prioritized roadmap
  - User says: "Targeted concern" → skill diagnose the character arc depth issue against the named framework and return focused, measurable fixes
  - User says: "Benchmark / improvement loop" → skill re-score against the same rubric, show the before/after delta per dimension, and update the roadmap

## Harness Architecture
```
intake/requirements
    │  evaluation-framework-selector → beat-mapper → scoring-engine → improvement-roadmap → synthesis
    ▼
[named frameworks] → [multi-dimensional scoring] → [prioritized roadmap] → [quality/compliance gates] → DELIVERABLE
```

## Evaluation Frameworks (world-renowned, citable)
- **Three-Act Structure & Save the Cat beat sheet** — Macro-structure mapping
- **Hero's Journey (Campbell/Vogler)** — Mythic arc analysis
- **Character arc (want vs need, Truby)** — Protagonist transformation
- **Scene/sequence pacing & tension curves** — Momentum diagnosis
- **Story-grid genre obligations** — Genre-expectation fulfillment

## Scoring Dimensions
1. Premise & stakes
2. Three-act/beat structure
3. Character arc depth
4. Conflict escalation
5. Pacing & momentum
6. Theme integration
7. Dialogue/voice
8. Genre-obligation fulfillment

## Full Sub-Skill Catalog
### `sub-evaluation-framework-selector`
- **Purpose:** Bind the audit to named, citable technical standards so findings are defensible.
- **Inputs:** Artifact metadata, sub-domain
- **Outputs:** Selected standard set with citations and the checklist each implies
- **Tools:** Read, WebSearch, WebFetch
- **Quality gate:** At least one named standard selected with citation and mapped checklist.
### `sub-beat-mapper`
- **Purpose:** Locate each structural beat in the actual text so structural gaps are concrete, not vague.
- **Inputs:** Synopsis or full text, target form
- **Outputs:** Beat-by-beat map with present/weak/missing tags
- **Tools:** Read
- **Quality gate:** Every major beat is located in the text or explicitly marked missing.
### `sub-scoring-engine`
- **Purpose:** Produce a transparent, dimension-by-dimension score (0-100 or band) with evidence for every sub-score.
- **Inputs:** Normalized profile, selected framework + rubric
- **Outputs:** Per-dimension scores, weighted total, strengths, and ranked weaknesses each tied to evidence
- **Tools:** Read, WebSearch
- **Quality gate:** Every dimension has a numeric score AND a one-line evidence/justification; no unscored dimension.
### `sub-improvement-roadmap`
- **Purpose:** Convert weaknesses into a sequenced, effort/impact-ranked action plan the user can execute.
- **Inputs:** Scored weaknesses, user constraints
- **Outputs:** Prioritized roadmap (Quick wins / Major projects / Long-term) with effort, impact, and success metric per item
- **Tools:** Read, Write
- **Quality gate:** Every recommendation has effort, impact, and a measurable success criterion.

## Skill File Format Specification
Each skill file uses YAML frontmatter (`name`, `description`) followed by: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates. `skills/main.md` is the harness entry point and invokes the sub-skills above in order.

## E2E Execution Flow
1. Parse the user request and uploaded artifact(s).
2. Run intake/requirements sub-skill; flag unknowns (no silent assumptions).
3. (No safety gate for this cluster.)
4. Select governing framework(s) and rubric.
5. Score every dimension with cited evidence.
6. Generate the prioritized roadmap (effort/impact + success metric).
7. Run quality/devil's-advocate review.
8. Synthesize the final professional deliverable; pass all quality gates before display.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: Save the Cat, The Story Grid, Writers Guild resources, Poetics / narratology references
- ArXiv categories: cs.CL
- Search queries: "narrative structure screenplay analysis", "story arc pacing", "character development narratology"
- Append format: dated entries with Title, Authors, Year, Venue, DOI/Link, Relevance.

## Supporting Tools Spec
`tools/knowledge_updater.py`: crawl4ai → fetch → parse → score (recency × relevance) → dedupe (URL/DOI hash) → append to `SECOND-KNOWLEDGE-BRAIN.md`. Schedule: weekly cron.

## Quality Gates (must all pass before output)
- Every scored dimension has evidence.
- At least one named framework cited.
- Roadmap items each have effort, impact, and a measurable success metric.
- Devil's-advocate review passed.

## Test Scenarios
1. **Full assessment** — Input: User submits a complete plot/screenplay structure analyzer artifact and asks for a full evaluation → Expected: Score every dimension with evidence, highlight premise & stakes and three-act/beat structure findings, deliver a prioritized roadmap
2. **Targeted concern** — Input: User reports a specific weakness in character arc depth → Expected: Diagnose the character arc depth issue against the named framework and return focused, measurable fixes
3. **Benchmark / improvement loop** — Input: User wants to compare a revised version against a prior baseline → Expected: Re-score against the same rubric, show the before/after delta per dimension, and update the roadmap

## Key Design Decisions
1. Scoring is always bound to named, citable frameworks — never ad hoc.
2. Intake forbids silent assumptions; unknowns are surfaced.
3. Roadmap is effort/impact-ranked and measurable.
4. Knowledge base is self-updating for trend alignment.
5. Devil's-advocate review is mandatory before output.
