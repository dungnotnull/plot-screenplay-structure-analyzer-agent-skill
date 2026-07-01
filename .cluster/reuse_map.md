# Cluster Sub-Skill Reuse Map — design-creative-media

> **Integration documentation** — Maps how `plot-screenplay-structure-analyzer` implements
> shared cluster sub-skills and where reuse opportunities exist with current and future
> cluster skills.

---

## Current Cluster State

**Active Skills**: 1
- ✅ `plot-screenplay-structure-analyzer` (Skill #104)

**Planned Skills**: 3
- 🚧 `character-dialog-analyzer`
- 🚧 `visual-story-board-validator`
- 🚧 `game-narrative-structurer`

---

## Sub-Skill Implementation Matrix

| Shared Sub-Skill | plot-screenplay-structure-analyzer | character-dialog-analyzer | visual-story-board-validator | game-narrative-structurer |
|------------------|-----------------------------------|---------------------------|------------------------------|---------------------------|
| shared-evaluation-framework-selector | ✅ Implemented as `sub-evaluation-framework-selector` | 🚧 Planned | 🚧 Planned | 🚧 Planned |
| shared-scoring-engine | ✅ Implemented as `sub-scoring-engine` | 🚧 Planned | 🚧 Planned | 🚧 Planned |
| shared-improvement-roadmap-generator | ✅ Implemented as `sub-improvement-roadmap` | 🚧 Planned | 🚧 Planned | 🚧 Planned |
| shared-quality-gate-validator | ✅ Integrated in main harness | 🚧 Planned | 🚧 Planned | 🚧 Planned |

---

## plot-screenplay-structure-analyzer Implementation Details

### Sub-Skill 1: Evaluation Framework Selector

**Implementation**: `skills/sub-evaluation-framework-selector.md`

**Frameworks Implemented**:
1. **Three-Act Structure & Save the Cat beat sheet**
   - Citation: Blake Snyder, *Save the Cat!* (2005)
   - Authority: Commercial screenwriting standard
   - Checklist: 15 beats, timing, quality indicators

2. **Hero's Journey (Campbell/Vogler)**
   - Citation: Joseph Campbell, *The Hero with a Thousand Faces* (1949); Christopher Vogler, *The Writer's Journey* (1992)
   - Authority: Academic mythic structure
   - Checklist: 17 stages across Departure, Initiation, Return

3. **Character Arc Theory (Truby)**
   - Citation: John Truby, *The Anatomy of Story* (2007)
   - Authority: Professional screenwriting pedagogy
   - Checklist: Weakness, Need, Want, Ghost, Opponent, Self-Revelation

4. **Story Grid Genre Obligations**
   - Citation: Shawn Coyne, *The Story Grid* (2015)
   - Authority: Editorial methodology
   - Checklist: Genre-specific obligatory scenes

**Shared Schema Compliance**: ✅ Full
- Outputs `selected_frameworks` array
- Each framework has `name`, `citation`, `checklist`
- Quality gate: at_least_one_framework_selected

**Reuse Potential**: High
- Other narrative skills can reuse framework selection logic
- Framework library can be extracted to cluster-level resource

---

### Sub-Skill 2: Scoring Engine

**Implementation**: `skills/sub-scoring-engine.md`

**Dimensions Implemented** (8 total, weight sum = 1.0):
1. **Premise & Stakes** (15%)
   - How compelling is the core conflict?
   - Evidence: High-concept, stakes, antagonist, ticking clock

2. **Three-Act/Beat Structure** (20%)
   - How well does story follow structural principles?
   - Evidence: Save the Cat beats present, timing, function

3. **Character Arc Depth** (20%)
   - How psychologically complex is the protagonist?
   - Evidence: Weakness, Need, Want, Ghost, Opponent, Self-Revelation

4. **Conflict Escalation** (10%)
   - Does pressure increase progressively?
   - Evidence: Escalation pattern, opposition organization

5. **Pacing & Momentum** (10%)
   - Does story move at appropriate speed?
   - Evidence: Rhythm matches genre, tension curve

6. **Theme Integration** (10%)
   - How consistently is theme woven?
   - Evidence: Theme Stated, tested in scenes, proven in Finale

7. **Dialogue/Voice** (5%)
   - How distinctive and effective is dialogue?
   - Evidence: Character distinction, subtext, lack of exposition

8. **Genre-Obligation Fulfillment** (10%)
   - Does story meet audience expectations?
   - Evidence: Genre checklist items present

**Shared Schema Compliance**: ✅ Full
- Outputs `dimension_scores` array
- Each dimension has `score`, `evidence`, `strengths`, `weaknesses`
- Outputs `overall_score` with `weighted` and `band`
- Quality gate: all_dimensions_scored

**Reuse Potential**: Medium
- Dimension selection is domain-specific
- Scoring rubric structure reusable
- Evidence format standardized

---

### Sub-Skill 3: Improvement Roadmap Generator

**Implementation**: `skills/sub-improvement-roadmap.md`

**Prioritization Categories**:
1. **Quick Wins** (High Impact / Low Effort)
2. **Major Projects** (High Impact / High Effort)
3. **Long-term** (Lower Impact / Any Effort)

**Output Structure**:
- Each item has: `action`, `effort`, `impact`, `success_metric`
- Items grouped by priority category
- Effort/Impact are Low/Medium/High
- Success metrics are measurable and specific

**Shared Schema Compliance**: ✅ Full
- Outputs `roadmap` object with `quick_wins`, `major_projects`, `long_term`
- Each item is complete `roadmap_item`
- Quality gate: all_items_measurable

**Reuse Potential**: High
- Prioritization logic domain-agnostic
- Item structure fully reusable
- Success metric format standardized

---

### Sub-Skill 4: Quality Gate Validator

**Implementation**: Integrated in `skills/main.md`

**Quality Gates Implemented**:
1. **Framework Cited**: At least one named framework referenced
2. **Dimensions Scored**: All 8 dimensions have scores
3. **Evidence Provided**: Each score has justification
4. **Roadmap Measurable**: All items have success metrics
5. **No Silent Assumptions**: Unknowns explicitly listed
6. **Degraded Mode Signalled**: Offline mode acknowledged

**Shared Schema Compliance**: ✅ Full
- Validates all standard quality gates
- Returns `validation_result` with `passed`, `gates`, `blocking_issues`
- Quality gate: no_blocking_issues

**Reuse Potential**: Very High
- Quality gate logic fully reusable
- Standard gates applicable across domains
- Extension point for domain-specific gates

---

## Reuse Opportunities (Outbound)

What `plot-screenplay-structure-analyzer` can provide to other cluster skills:

### To character-dialog-analyzer (Planned)

**Reusable Components**:
1. **Evaluation Framework Selector Pattern**
   - How to select dialogue theory frameworks (McKee, Egri, etc.)
   - Citation format for dialogue authorities

2. **Scoring Rubric Structure**
   - 8-dimension model can be adapted for dialogue
   - Evidence-based scoring approach

3. **Quality Gate Logic**
   - Gate validation framework
   - Blocking issue handling

**Shared Resources**:
- `SECOND-KNOWLEDGE-BRAIN.md` → Dialogue theory section
- Framework citation library → Add dialogue frameworks

---

### To visual-story-board-validator (Planned)

**Reusable Components**:
1. **Evaluation Framework Selector Pattern**
   - How to select visual narrative frameworks (McCloud, Eisner, etc.)
   - Citation format for visual storytelling authorities

2. **Improvement Roadmap Generator**
   - Full reuse of prioritization logic
   - Success metric format

3. **Quality Gate Validator**
   - Full reuse of gate validation
   - Add visual-specific gates (panel flow, visual clarity)

**Shared Resources**:
- Framework citation library → Add visual frameworks
- Quality gate definitions → Extend for visual domain

---

### To game-narrative-structurer (Planned)

**Reusable Components**:
1. **Character Arc Scoring**
   - Truby framework directly applicable to game protagonists
   - Dimension: Character Arc Depth can be reused

2. **Three-Act Structure Mapping**
   - Save the Cat beats applicable to linear game narratives
   - Adapt for branching stories

3. **Genre Obligation Framework**
   - Genre expectations apply to games
   - Extend for game-specific genres (RPG, FPS, etc.)

**Shared Resources**:
- `SECOND-KNOWLEDGE-BRAIN.md` → Character arc, structure sections
- Genre obligation checklists → Add game genres

---

## Reuse Opportunities (Inbound)

What `plot-screenplay-structure-analyzer` could receive from future skills:

### From character-dialog-analyzer (When Available)

**Potential Reuse**:
1. **Dialogue Quality Analysis**
   - Integrate dialogue scoring as dimension 7 (currently lightweight)
   - Use character-dialog-analyzer for deep dialogue analysis

2. **Character Voice Framework**
   - Reuse voice distinctiveness rubric
   - Inform character arc depth scoring

**Integration Point**:
- Main harness → Invoke character-dialog-analyzer for Dialogue/Voice dimension
- Output synthesis → Merge dialogue analysis into full scorecard

---

### From visual-story-board-validator (When Available)

**Potential Reuse**:
1. **Visual Narrative Understanding**
   - For graphic novel screenplay analysis
   - Inform pacing dimension

2. **Panel Flow Analysis**
   - Inform structure dimension for visual media
   - Adapt beat sheet for visual pacing

**Integration Point**:
- Main harness → Invoke visual-story-board-validator if artifact is graphic novel
- Output synthesis → Merge visual analysis into structure scorecard

---

## Cross-Skill Integration Scenarios

### Scenario 1: Graphic Novel Screenplay Analysis

**User Request**: "Analyze my graphic novel script"

**Flow**:
```
1. plot-screenplay-structure-analyzer (main)
   ↓ Detects artifact type = graphic novel

2. visual-story-board-validator (sub-contracted)
   ↓ Analyzes panel flow, visual clarity, visual narrative

3. plot-screenplay-structure-analyzer (synthesis)
   ↓ Merges visual analysis with narrative structure analysis

4. Combined Output
   - Structure scorecard (narrative beats + visual flow)
   - Character arc (standard)
   - Visual storytelling recommendations
```

---

### Scenario 2: Video Game Narrative Analysis

**User Request**: "Analyze my game story"

**Flow**:
```
1. plot-screenplay-structure-analyzer (main)
   ↓ Detects artifact type = game narrative

2. plot-screenplay-structure-analyzer (standard analysis)
   ↓ Three-act structure, character arc, theme

3. game-narrative-structurer (sub-contracted)
   ↓ Branching analysis, agency evaluation, player choice impact

4. Combined Output
   - Linear narrative analysis (standard)
   - Branching structure analysis (game-specific)
   - Character arc in branching context
   - Recommendations for both linear and interactive elements
```

---

### Scenario 3: Novel with Heavy Dialogue

**User Request**: "Analyze my dialogue-heavy novel"

**Flow**:
```
1. plot-screenplay-structure-analyzer (main)
   ↓ Standard narrative analysis

2. character-dialog-analyzer (sub-contracted)
   ↓ Deep dialogue quality analysis

3. plot-screenplay-structure-analyzer (synthesis)
   ↓ Enhances Dialogue/Voice dimension with detailed analysis

4. Combined Output
   - Standard scorecard (all dimensions)
   - Enhanced Dialogue/Voice score with character-by-character breakdown
   - Dialogue-specific roadmap items
```

---

## Implementation Timeline

### Phase 5 (Current)
- ✅ Document shared sub-skill schema
- ✅ Map current implementation to shared schema
- ✅ Identify reuse opportunities
- ✅ Create integration scenarios

### Phase 6 (Future)
- 🚧 Implement character-dialog-analyzer
- 🚧 Implement visual-story-board-validator
- 🚧 Implement game-narrative-structurer
- 🚧 Wire cross-skill integration
- 🚧 Test end-to-end scenarios

---

## Cluster Benefits

**By Implementing Shared Sub-Skills**:

1. **Reduced Duplication**
   - Common logic written once, reused across skills
   - Framework citation library shared
   - Quality gate validation centralized

2. **Consistent User Experience**
   - All cluster skills output in same format
   - Familiar structure across domains
   - Predictable quality expectations

3. **Faster Skill Development**
   - New skills implement 4 sub-skills (vs. building from scratch)
   - Shared schema provides clear template
   - Integration patterns documented

4. **Cross-Skill Analysis**
   - Complex artifacts analyzed by multiple skills
   - Combined insights from domain experts
   - Comprehensive recommendations

---

## Maintenance Notes

**Schema Version**: 1.0.0
**Last Updated**: 2026-07-01

**When to Update This Document**:
- New skill joins cluster
- Shared schema changes
- New reuse opportunity identified
- Integration scenario tested

**Backward Compatibility**:
- All shared sub-skills maintain backward compatibility
- New fields added non-breakingly
- Deprecation announced 2 versions ahead

---

**End of Reuse Map**

*Last updated: 2026-07-01*
*Maintainer: design-creative-media cluster*
