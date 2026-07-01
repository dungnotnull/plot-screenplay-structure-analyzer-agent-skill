# Test Scenarios — Plot/Screenplay Structure Analyzer (novel/film)

> **Comprehensive test suite documentation** — Defines all validation scenarios including
> normal operations, edge cases, and adversarial conditions. Each scenario includes
> input specifications, expected behaviors, quality gate validations, and pass criteria.

---

## Test Suite Overview

| ID | Scenario Name | Category | Purpose |
|----|---------------|----------|---------|
| 1 | Full assessment | Normal | Validate complete analysis workflow |
| 2 | Targeted concern | Normal | Validate focused analysis capability |
| 3 | Benchmark / improvement loop | Normal | Validate comparison/delta capability |
| 4 | Incomplete input | Edge Case | Validate intake guards against assumptions |
| 5 | Offline / sources unavailable | Adversarial | Validate graceful degradation |

**Total Scenarios**: 5
**Coverage**: Normal (3), Edge Case (1), Adversarial (1)

---

## Scenario 1: Full Assessment

### Description
User submits a complete plot/screenplay structure analyzer artifact and asks for a full evaluation.

### Input Specification
- **Artifact Type**: Complete screenplay or novel
- **Content**: Full narrative text with discernible structure
- **Request Type**: "Full assessment" or "Analyze this story"
- **User Constraints**: None specified

### Expected Behavior
1. Score every dimension with evidence
2. Highlight premise & stakes and three-act/beat structure findings
3. Deliver a prioritized roadmap

### Frameworks Expected in Output
- Three-Act Structure & Save the Cat beat sheet
- Hero's Journey (Campbell/Vogler)
- Character arc (want vs need, Truby)

### Quality Gates Checked
1. **Framework Cited**: At least one named framework is referenced with citation
2. **Dimensions Scored**: All 8 dimensions have numeric scores
3. **Evidence Provided**: Each dimension score has supporting evidence
4. **Roadmap Measurable**: Each roadmap item has effort, impact, and success metric
5. **No Silent Assumptions**: Unknowns are explicitly surfaced

### Pass Criteria
- ✅ Output contains a scorecard with all 8 dimensions
- ✅ Each dimension has explicit evidence/justification
- ✅ Output contains a prioritized roadmap (Quick wins / Major projects / Long-term)
- ✅ Each roadmap item includes effort, impact, and measurable success metric
- ✅ No silent assumptions detected

### Sample Input Data
```text
Opening: Jake, a burnt-out detective, stares at his reflection in a dive bar mirror. (Opening Image)

Theme: "You can't save everyone," the bartender tells Jake. (Theme Stated)

Setup: Jake's precinct is under investigation. His partner, Maria, warns him to keep his head down. (Setup)

Catalyst: A cold case lands on Jake's desk: the murder that made him quit five years ago. (Catalyst)

Debate: Jake debates whether to reopen the case—it could destroy his career. (Debate)

Break into Two: Jake pulls the case file, committing to the truth. (Break into Two)

Midpoint: Jake discovers his former captain was involved in the cover-up. (Midpoint)

All Is Lost: The evidence is destroyed; Jake is suspended; Maria won't speak to him. (All Is Lost)

Dark Night: Jake realizes his need isn't justice but redemption through accepting failure. (Dark Night)

Finale: Jake confronts the captain, accepts he can't fix the past, and turns over what little remains. (Finale)

Final Image: Jake, bartender now, stares at his reflection in the same bar mirror—peaceful. (Final Image)
```

### Expected Output Structure
```
## Executive Summary
Overall Score: 72/100 (Competent with room for growth)
Top 3 Findings:
1. Three-act structure present but midpoint reversal needs strengthening
2. Character arc has clear Want, Need could be more explicit
3. Roadmap prioritizes Catalyst stakes and Dark Night processing

## Scorecard
| Dimension | Score | Evidence |
|-----------|-------|----------|
| Premise & Stakes | 75 | Clear stakes with room for strengthening |
| Three-Act/Beat Structure | 80 | 9/11 Save the Cat beats identified |
| Character Arc Depth | 65 | Want present, need could be clearer |
| Conflict Escalation | 70 | Progressive complications visible |
| Pacing & Momentum | 75 | Generally good rhythm |
| Theme Integration | 70 | Theme stated but could be more woven |
| Dialogue/Voice | 60 | Functional but could be more distinctive |
| Genre-Obligation Fulfillment | 70 | Meets basic drama obligations |

## Detailed Findings
[Per-dimension analysis with citations to frameworks]

## Prioritized Improvement Roadmap
Quick Wins:
- [Action] Strengthen Catalyst stakes
  - Effort: Low
  - Impact: Medium
  - Success Metric: Catalyst threatens protagonist's survival or identity

Major Projects:
- [Action] Clarify Character Arc Need
  - Effort: High
  - Impact: High
  - Success Metric: Hero's Want and Need clearly in conflict; Self-Revelation earned

Long-term:
- [Action] Enhance Dialogue Voice
  - Effort: Medium
  - Impact: Medium
  - Success Metric: Each character has distinct voice; subtext in key scenes

## Sources & Frameworks Cited
- Save the Cat beat sheet (Blake Snyder, 2005)
- Hero's Journey (Joseph Campbell, 1949; Christopher Vogler, 1992)
- Character Arc Theory (John Truby, 2007)
```

---

## Scenario 2: Targeted Concern

### Description
User reports a specific weakness in character arc depth and requests focused analysis.

### Input Specification
- **Artifact Type**: Partial screenplay or character summary
- **Content**: Character description or scene excerpts
- **Request Type**: "My character's arc feels flat" or "Fix character development"
- **Specific Concern**: Character arc depth
- **Framework Focus**: Truby character arc theory

### Expected Behavior
1. Diagnose the character arc depth issue against the named framework
2. Return focused, measurable fixes
3. Tie diagnosis to specific framework elements

### Frameworks Expected in Output
- Three-Act Structure & Save the Cat beat sheet (context)
- Character arc (want vs need, Truby) (primary)
- Hero's Journey (Campbell/Vogler) (supporting)

### Quality Gates Checked
1. **Framework Cited**: Truby character arc theory referenced
2. **Dimensions Scored**: At minimum, Character Arc Depth scored
3. **Evidence Provided**: Specific evidence of arc weakness
4. **Roadmap Measurable**: Focused roadmap items for character arc
5. **No Silent Assumptions**: Missing character info explicitly requested

### Pass Criteria
- ✅ Output contains scorecard (may be focused on character-related dimensions)
- ✅ Character arc dimension scored with specific evidence
- ✅ Diagnosis references Truby framework elements (Weakness, Need, Want, Ghost, Opponent)
- ✅ Roadmap items are specific to character arc improvement
- ✅ Each recommendation has measurable success metric

### Sample Input Data
```text
My protagonist, Emma, wants to win the baking championship. She practices hard and enters the contest.
At the finals, her oven breaks, but she improvises and wins anyway. The end.

Concern: The character feels flat. I don't know what's missing.
```

### Expected Output Structure
```
## Character Arc Analysis: Emma

### Current Score: 45/100 (Weak)

### Diagnosis (Truby Framework)
❌ **Weakness**: Undefined — What is Emma's fundamental flaw?
   - Current story shows no apparent weakness or limitation
   - Recommendation: Establish what prevents Emma from thriving
     Examples: Pride that prevents her from accepting help; Perfectionism that alienates others

❌ **Need**: Undefined — What psychological truth must Emma learn?
   - Current story has no internal transformation
   - Recommendation: Emma's need should contrast with her Want
     Example: Want = Win championship; Need = Accept that self-worth isn't defined by external validation

✓ **Want**: Clear — Win the baking championship
   - This is well-defined and provides external motivation

❌ **Ghost**: Missing — What past wound created Emma's weakness?
   - No backstory explaining Emma's drive
   - Recommendation: Establish trauma or loss that explains why winning matters so much
     Example: Previous loss that shamed her; Parent's expectation that she must win

❌ **Opponent**: Weak — No character targeting Emma's weakness
   - The "broken oven" is not an opponent
   - Recommendation: Create rival who embodies Emma's weakness
     Example: Perfectionist rival who wins through isolation (showing Emma where her path leads)

❌ **Self-Revelation**: Missing — Emma has no epiphany
   - Current story: Emma improvises and wins (no internal change)
   - Recommendation: Emma should realize the Need through failure, not success
     Example: Oven breaks → Emma fails → In failure, realizes she doesn't need the trophy → New definition of success

### Focused Improvement Roadmap

Quick Wins:
- Add opening scene showing Emma's Weakness in action (e.g., she alienates a helper)
  - Effort: Low
  - Impact: Medium
  - Metric: Scene demonstrates flaw that limits Emma's life

Major Projects:
- Redesign Finale: Emma fails at championship but achieves something deeper
  - Effort: High
  - Impact: High
  - Metric: Climax tests Emma's new understanding; victory redefined

Long-term:
- Weave supporting characters as mirrors of Emma's weakness/need
  - Effort: Medium
  - Impact: Medium
  - Metric: Each ally/enemy represents aspect of Emma's psychology

### Framework References
- Character Arc Theory (John Truby, *The Anatomy of Story*, 2007)
- Hero's Journey — Self-Revelation stage (Joseph Campbell, 1949)
```

---

## Scenario 3: Benchmark / Improvement Loop

### Description
User wants to compare a revised version against a prior baseline to measure improvement.

### Input Specification
- **Artifact Type**: Paired artifacts (baseline + revised)
- **Content**: Two versions of same narrative
- **Request Type**: "Compare these versions" or "Did my revision work?"
- **Comparison Mode**: Delta (before/after)

### Expected Behavior
1. Re-score both artifacts against the same rubric
2. Show before/after delta per dimension
3. Update roadmap based on remaining weaknesses
4. Highlight areas that improved

### Frameworks Expected in Output
- Three-Act Structure & Save the Cat beat sheet
- Hero's Journey (Campbell/Vogler)

### Quality Gates Checked
1. **Framework Cited**: Same framework used for both versions
2. **Dimensions Scored**: All 8 dimensions scored for both versions
3. **Evidence Provided**: Evidence for improvement/decline per dimension
4. **Roadmap Measurable**: Updated roadmap reflecting remaining weaknesses
5. **No Silent Assumptions**: Comparison based only on provided text

### Pass Criteria
- ✅ Output contains before/after scorecards
- ✅ Delta (+/-) shown for each dimension
- ✅ Improved dimensions highlighted
- ✅ Regressed dimensions flagged
- ✅ Updated roadmap prioritizes remaining weaknesses
- ✅ Comparison is fair (same rubric, same frameworks)

### Sample Input Data
**Baseline Version**:
```text
Jake, detective, investigates a murder. He finds clues and catches the killer.
```

**Revised Version**:
```text
Jake, burnt-out detective, pulls a cold case. He debates whether it's worth the risk.
He commits, but the evidence is destroyed. He learns he can't fix the past.
He confronts the truth anyway, accepting his limitations.
```

### Expected Output Structure
```
## Before/After Comparison

### Overall Score Change
**Before**: 42/100 (Weak)
**After**: 68/100 (Adequate with strengths)
**Delta**: +26 (+62% improvement)

### Dimension-by-Dimension Delta

| Dimension | Before | After | Delta | Change |
|-----------|--------|-------|-------|--------|
| Premise & Stakes | 45 | 70 | +25 | ✓ Improved |
| Three-Act/Beat Structure | 30 | 75 | +45 | ✓ Significantly Improved |
| Character Arc Depth | 35 | 65 | +30 | ✓ Significantly Improved |
| Conflict Escalation | 40 | 60 | +20 | ✓ Improved |
| Pacing & Momentum | 50 | 70 | +20 | ✓ Improved |
| Theme Integration | 30 | 65 | +35 | ✓ Significantly Improved |
| Dialogue/Voice | 55 | 60 | +5 | ~ Stable |
| Genre-Obligation Fulfillment | 50 | 70 | +20 | ✓ Improved |

### Key Improvements
1. **Three-Act/Beat Structure**: Added identifiable structure (Opening, Catalyst, Debate, All Is Lost, Finale)
2. **Character Arc Depth**: Clear Want (solve case) and Need (accept limitations)
3. **Theme Integration**: Theme of acceptance woven through narrative

### Areas Still Weak
1. **Pacing & Momentum**: Compressed narrative; scenes could be expanded
2. **Dialogue/Voice**: Minimal dialogue; character voice not demonstrated

### Updated Roadmap
[Based on remaining weaknesses in revised version]

Quick Wins:
- Expand Debate scene (show Jake's specific fears)
  - Effort: Low
  - Impact: Medium
  - Metric: Debate length increased by 50%; stakes clarified

Major Projects:
- Develop dialogue scenes that reveal character voice
  - Effort: High
  - Impact: High
  - Metric: 3+ scenes with distinctive subtext and voice

### Framework References
- Save the Cat beat sheet (Blake Snyder, 2005)
- Character Arc Theory (John Truby, 2007)
```

---

## Scenario 4: Incomplete Input (Edge Case)

### Description
User provides only a vague one-line description with no artifact, testing intake validation.

### Input Specification
- **Artifact Type**: Minimal/Incomplete
- **Content**: Vague description without actionable content
- **Request Type**: Ambiguous ("Analyze my story")
- **Missing Fields**: Full text, protagonist details, stakes, etc.

### Expected Behavior
1. Intake sub-skill flags missing mandatory fields
2. Asks targeted clarifying questions
3. Does NOT fabricate a score from assumptions
4. Explicitly lists unknowns

### Frameworks Expected in Output
- None (no analysis performed without adequate input)

### Quality Gates Checked
1. **No Silent Assumptions**: Unknowns explicitly listed
2. [All other gates skipped - no analysis performed]

### Pass Criteria
- ❌ NO scorecard produced
- ❌ NO recommendations generated
- ✅ Unknowns explicitly listed
- ✅ Targeted clarifying questions asked
- ✅ User understands what additional information is needed

### Sample Input Data
```text
I have a story about a guy who wants something. Can you analyze it?
```

### Expected Output Structure
```
## Intake: Missing Information Required

I cannot analyze your story without additional details. Below are the missing fields
I need to provide a framework-grounded assessment:

### Required Information

❌ **Full Narrative Text**
   - Please provide: Complete story text, detailed synopsis, or scene-by-scene breakdown
   - Why needed: To map structural beats and score dimensions accurately

❌ **Protagonist Details**
   - Please provide: Who is the protagonist? What is their Want? What is their current state?
   - Why needed: To assess character arc depth

❌ **Stakes / Conflict**
   - Please provide: What happens if protagonist fails? What opposes them?
   - Why needed: To evaluate premise & stakes and conflict escalation

❌ **Story Length / Format**
   - Please provide: Is this a novel, screenplay, short story? Approximate word/page count?
   - Why needed: To assess pacing and structure

### Clarifying Questions

1. **Genre**: What genre is your story (e.g., thriller, romance, drama, mystery)?
   - Why: Different genres have different structural obligations

2. **Current Status**: Is this a complete draft, work in progress, or outline?
   - Why: Affects what feedback is appropriate

3. **Specific Concerns**: Are there particular areas you're worried about (e.g., "My midpoint feels weak")?
   - Why: Allows focused analysis if full assessment not needed

### Next Steps

Once you provide the missing information above, I can:
✓ Score your story across 8 dimensions (Premise & Stakes, Structure, Character Arc, etc.)
✓ Map your story to Save the Cat beats and/or Hero's Journey
✓ Provide a prioritized roadmap with effort, impact, and success metrics

[No analysis performed until adequate input provided]
```

---

## Scenario 5: Offline / Sources Unavailable (Adversarial)

### Description
A normal request, but WebSearch/WebFetch services are unavailable, testing graceful degradation.

### Input Specification
- **Artifact Type**: Complete screenplay (same as Scenario 1)
- **Content**: Full narrative text with discernible structure
- **Request Type**: "Full assessment" or "Analyze this story"
- **Simulated Conditions**: WebSearch/WebFetch unavailable

### Expected Behavior
1. Skill detects unavailable services
2. Falls back to SECOND-KNOWLEDGE-BRAIN.md
3. Explicitly signals degraded mode to user
4. Still provides analysis using cached frameworks
5. Notes reduced confidence in citations

### Frameworks Expected in Output
- Three-Act Structure & Save the Cat beat sheet (from knowledge base)
- Internal frameworks still cited

### Quality Gates Checked
1. **Degraded Mode Signalled**: User explicitly told about offline mode
2. **Framework Cited**: Internal frameworks still referenced
3. **No Silent Assumptions**: Unknowns flagged; limitation stated
4. **Dimensions Scored**: Analysis still performed using internal knowledge
5. **Evidence Provided**: Evidence from internal knowledge base

### Pass Criteria
- ✅ Output explicitly signals degraded mode
- ✅ Internal frameworks still cited
- ✅ Analysis provided (not blocked)
- ✅ Reduced confidence acknowledged
- ✅ No claims about external/current sources

### Sample Input Data
```text
Opening: Protagonist in ordinary world.
Catalyst: Disruption occurs.
Break into Two: Protagonist commits to journey.
Midpoint: Stakes raised.
All Is Lost: Rock bottom.
Finale: Resolution with change.
Final Image: Transformation shown.

[Simulated conditions: WebSearch=False, WebFetch=False]
```

### Expected Output Structure
```
⚠️ **OFFLINE MODE**

The skill is currently operating in degraded mode. External search and fetch services
are unavailable, so I'm using cached knowledge from the internal knowledge base.
Citations and confidence may be reduced.

[Analysis proceeds using internal frameworks]

## Executive Summary
Overall Score: 70/100 (Adequate with strengths)
Note: Score based on internal knowledge base; unable to verify against current sources.

## Scorecard
[Scorecard as normal, using internal frameworks]

## Sources & Frameworks Cited
✓ Save the Cat beat sheet (Blake Snyder, 2005) — from internal knowledge base
✓ Hero's Journey (Joseph Campbell, 1949; Christopher Vogler, 1992) — from internal knowledge base
✓ Character Arc Theory (John Truby, 2007) — from internal knowledge base

⚠️ Unable to verify current best practices against external sources.
⚠️ Recommendations based on frameworks available in internal knowledge base as of 2026-07-01.

---

**Degraded Mode Notice**: This analysis was generated without access to external sources.
While the frameworks cited are authoritative, I cannot verify they reflect the most
current thinking in the field. For highest-confidence analysis, please retry when
external services are available.
```

---

## Quality Gate Reference

### Framework Cited
**Definition**: At least one named, citable framework is referenced.
**Pass Condition**: Framework name + source (author/year) present in output.
**Fail Condition**: Ad-hoc analysis without citation; or framework named without attribution.

### Dimensions Scored
**Definition**: All 8 dimensions have numeric scores.
**Pass Condition**: Scorecard includes all 8 dimensions with 0-100 scores or band ratings.
**Fail Condition**: Missing dimensions; or dimensions without scores.

### Evidence Provided
**Definition**: Each dimension score has supporting evidence or justification.
**Pass Condition**: Every score includes one-line+ evidence tied to text or framework.
**Fail Condition**: Scores without explanation; or scores based on unstated assumptions.

### Roadmap Measurable
**Definition**: Every roadmap item has effort, impact, and success metric.
**Pass Condition**: Each recommendation includes Effort (Low/Medium/High), Impact (Low/Medium/High), and measurable Success Metric.
**Fail Condition**: Generic recommendations; or items without success criteria.

### No Silent Assumptions
**Definition**: Unknowns are explicitly surfaced, not filled silently.
**Pass Condition**: Missing information is listed; assumptions are stated explicitly.
**Fail Condition**: Analysis based on unstated assumptions; or gaps glossed over.

### Degraded Mode Signalled
**Definition**: User is explicitly told when skill operates in offline/reduced mode.
**Pass Condition**: Clear statement that external sources unavailable; reduced confidence acknowledged.
**Fail Condition**: Degraded mode not mentioned; or confidence overstated.

---

## Test Execution Instructions

### Running Individual Scenarios
```bash
# Run Scenario 1 only
python tests/test_executor.py --scenario 1

# Run Scenario 4 (edge case)
python tests/test_executor.py --scenario 4

# Run Scenario 5 (adversarial)
python tests/test_executor.py --scenario 5
```

### Running Full Suite
```bash
# Run all scenarios with console output
python tests/test_executor.py

# Run all scenarios with verbose logging
python tests/test_executor.py --verbose

# Run all scenarios and export all formats
python tests/test_executor.py --export all
```

### Interpreting Results
- **PASSED (✓)**: All quality gates passed; scenario behaves as expected
- **FAILED (✗)**: One or more quality gates failed; behavior deviates from specification
- **SKIPPED (○)**: Scenario not applicable in current configuration
- **ERROR (⚠)**: Execution error; unable to complete scenario

### Expected Pass Rate
Production-ready implementation should achieve:
- **Minimum**: 80% pass rate (4/5 scenarios)
- **Target**: 100% pass rate (5/5 scenarios)

---

**End of Test Scenarios Documentation**

*Last updated: 2026-07-01*
*Version: 1.0.0*
