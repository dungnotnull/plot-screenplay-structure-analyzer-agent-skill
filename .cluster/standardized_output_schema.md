# Standardized Output Schema — design-creative-media Cluster

> **Output format specification** — Defines the exact structure and format for all
> skill outputs within the design-creative-media cluster. Ensures cross-skill
> compatibility and consistent user experience.

---

## Schema Version

**Version**: 1.0.0
**Last Updated**: 2026-07-01
**Status**: Production Ready

---

## Output Formats

Skills in this cluster support two output formats:

1. **Markdown** (primary) - Human-readable, suitable for display
2. **JSON** (secondary) - Machine-readable, suitable for APIs and integration

Both formats carry identical information structures.

---

## Complete Output Schema

### Root Object

```yaml
skill_output:
  # Required fields
  metadata: Metadata                     # Required
  executive_summary: ExecutiveSummary    # Required
  scorecard: Scorecard                   # Required
  detailed_findings: DetailedFindings    # Required
  prioritized_roadmap: Roadmap           # Required
  sources_cited: Sources                 # Required
  quality_validation: QualityValidation  # Required

  # Optional fields (domain-specific)
  domain_specific_data: object           # Optional
  appendices: array                      # Optional
```

---

### 1. Metadata

```yaml
metadata:
  skill_id: integer                      # Required: Unique skill identifier
  skill_name: string                    # Required: Human-readable skill name
  skill_version: string                  # Required: Semantic version (e.g., "1.0.0")
  cluster_id: string                    # Required: Cluster identifier
  cluster_version: string               # Required: Cluster schema version
  timestamp: string                     # Required: ISO 8601 datetime
  execution_time_ms: integer            # Required: Execution duration in milliseconds

  # Optional metadata
  artifact_analyzed: string             # Optional: Type/nature of artifact
  analysis_mode: string                 # Optional: "full", "targeted", "comparison"
  frameworks_used: array[string]        # Optional: List of frameworks applied
  confidence_level: string              # Optional: "High", "Medium", "Low"
  degraded_mode: boolean                # Optional: True if offline/degraded
```

**Example**:
```json
{
  "skill_id": 104,
  "skill_name": "plot-screenplay-structure-analyzer",
  "skill_version": "1.0.0",
  "cluster_id": "design-creative-media",
  "cluster_version": "1.0.0",
  "timestamp": "2026-07-01T12:00:00Z",
  "execution_time_ms": 1500,
  "artifact_analyzed": "complete_screenplay",
  "analysis_mode": "full",
  "frameworks_used": [
    "Save the Cat beat sheet",
    "Hero's Journey (Campbell/Vogler)",
    "Character Arc Theory (Truby)"
  ],
  "confidence_level": "High",
  "degraded_mode": false
}
```

---

### 2. Executive Summary

```yaml
executive_summary:
  overall_score:
    value: integer                      # Required: 0-100
    band: string                        # Required: "Exceptional", "Strong", "Adequate", "Weak", "Failed"
    change_from_baseline: integer       # Optional: For comparison mode, delta points

  top_findings: array[string]           # Required: 3 highest-leverage findings
  overall_assessment: string             # Required: 2-3 sentence summary

  # Optional fields
  key_strengths: array[string]          # Optional: Top 3 strengths
  key_weaknesses: array[string]         # Optional: Top 3 weaknesses
  primary_recommendation: string        # Optional: Single most important action
```

**Example**:
```json
{
  "overall_score": {
    "value": 72,
    "band": "Adequate",
    "change_from_baseline": null
  },
  "top_findings": [
    "Three-act structure present but midpoint reversal needs strengthening",
    "Character arc has clear Want, Need could be more explicit",
    "Pacing generally good but Act IIa could be more tightly focused"
  ],
  "overall_assessment": "This screenplay demonstrates solid structural fundamentals with identifiable Save the Cat beats. The protagonist's journey is clear, but the character arc would benefit from more explicit Want/Need conflict and a stronger Self-Revelation moment.",
  "key_strengths": [
    "Clear inciting incident that disrupts status quo",
    "Identifiable three-act progression",
    "Stakes established early"
  ],
  "key_weaknesses": [
    "Midpoint doesn't significantly shift story direction",
    "Character need not explicitly tested",
    "Theme integration could be more woven throughout"
  ],
  "primary_recommendation": "Strengthen the midpoint by having it reveal information that fundamentally changes how the protagonist understands the conflict."
}
```

---

### 3. Scorecard

```yaml
scorecard:
  - dimension: string                   # Required: Dimension name
    score: integer                      # Required: 0-100
    band: string                        # Required: Score band
    weight: number                      # Required: Weight in overall score (0.0-1.0)
    weighted_score: number              # Required: score × weight

    evidence: string                    # Required: One-line justification
    strengths: array[string]            # Optional: Specific strengths in this dimension
    weaknesses: array[string]           # Optional: Specific weaknesses in this dimension

    # Optional comparison fields
    baseline_score: integer             # Optional: Score in baseline (for comparison)
    delta: integer                      # Optional: Change from baseline
    change_direction: string            # Optional: "improved", "declined", "stable"
```

**Standard Bands**:
- **90-100**: Exceptional
- **75-89**: Strong
- **60-74**: Adequate
- **40-59**: Weak
- **0-39**: Failed

**Example**:
```json
{
  "scorecard": [
    {
      "dimension": "Premise & Stakes",
      "score": 75,
      "band": "Strong",
      "weight": 0.15,
      "weighted_score": 11.25,
      "evidence": "Clear stakes with room for strengthening; antagonist creates meaningful threat",
      "strengths": [
        "High-concept premise",
        "Clear antagonist motivation",
        "Immediate stakes established"
      ],
      "weaknesses": [
        "Ticking clock could be more explicit",
        "Stakes could be raised at midpoint"
      ]
    },
    {
      "dimension": "Three-Act/Beat Structure",
      "score": 80,
      "band": "Strong",
      "weight": 0.20,
      "weighted_score": 16.0,
      "evidence": "9/11 Save the Cat beats identified; timing generally appropriate",
      "strengths": [
        "Catalyst disrupts status quo",
        "Break into Two is irreversible",
        "Finale demonstrates change"
      ],
      "weaknesses": [
        "Midpoint reversal could be stronger",
        "Debate scene could be longer"
      ]
    }
  ]
}
```

---

### 4. Detailed Findings

```yaml
detailed_findings:
  - dimension: string                   # Required: Dimension name
    score: integer                      # Required: 0-100
    band: string                        # Required: Score band

    analysis: string                    # Required: Detailed analysis (2-4 paragraphs)
    framework_references: array[string] # Required: Frameworks cited for this analysis

    specific_recommendations: array[string]  # Optional: Dimension-specific recommendations

    # Optional evidence breakdown
    evidence_breakdown:                 # Optional
      present_elements: array[string]  # What's working
      missing_elements: array[string]   # What's missing/weak
      examples_cited: array[string]     # Specific examples from text
```

**Example**:
```json
{
  "detailed_findings": [
    {
      "dimension": "Character Arc Depth",
      "score": 65,
      "band": "Adequate",
      "analysis": "The protagonist, Jake, has a clear external Want (solve the cold case) but his internal Need is less explicit. The story establishes a Ghost (the past murder that made him quit), but the Weakness-Need conflict could be more pronounced. The Opponent (the former captain) mirrors Jake's flaw but could more directly exploit it. The All Is Lost moment creates opportunity for Self-Revelation, but the epiphany could be more clearly earned through failure.",
      "framework_references": [
        "Character Arc Theory (John Truby, The Anatomy of Story, 2007)",
        "Hero's Journey - Self-Revelation stage (Joseph Campbell, 1949)"
      ],
      "specific_recommendations": [
        "Clarify Jake's Need: what truth must he learn to thrive?",
        "Strengthen the All Is Lost moment to force Jake's epiphany",
        "Ensure the Finale requires Jake to choose Need over Want"
      ],
      "evidence_breakdown": {
        "present_elements": [
          "Clear Want (solve case)",
          "Ghost established (past trauma)",
          "Opponent exists (captain)"
        ],
        "missing_elements": [
          "Explicit Weakness stated",
          "Clear Need articulated",
          "Self-Revelation earned through failure"
        ],
        "examples_cited": [
          "Jake's initial reluctance (Debate) hints at Weakness",
          "Destruction of evidence (All Is Lost) creates epiphany opportunity",
          "Final confrontation (Finale) tests learned lesson"
        ]
      }
    }
  ]
}
```

---

### 5. Prioritized Roadmap

```yaml
prioritized_roadmap:
  quick_wins: array[RoadmapItem]       # High Impact / Low Effort
  major_projects: array[RoadmapItem]   # High Impact / High Effort
  long_term: array[RoadmapItem]        # All other items

RoadmapItem:
  action: string                       # Required: What to do (imperative verb phrase)
  effort: string                       # Required: "Low", "Medium", "High"
  impact: string                       # Required: "Low", "Medium", "High"
  priority_score: number               # Required: Impact / Effort ratio

  success_metric: string               # Required: Measurable completion criterion
  category: string                     # Optional: Dimension or area this addresses
  estimated_timeframe: string          # Optional: Time estimate (e.g., "1-2 weeks")
  dependencies: array[string]          # Optional: Other items this depends on

  rationale: string                    # Optional: Why this recommendation
  how_to: string                       # Optional: Brief implementation guidance
```

**Example**:
```json
{
  "prioritized_roadmap": {
    "quick_wins": [
      {
        "action": "Strengthen Catalyst stakes",
        "effort": "Low",
        "impact": "Medium",
        "priority_score": 2.0,
        "success_metric": "Catalyst threatens protagonist's survival or identity",
        "category": "Premise & Stakes",
        "estimated_timeframe": "1-2 days",
        "rationale": "Higher stakes create stronger audience investment",
        "how_to": "Add personal consequence if protagonist fails to respond to Catalyst"
      }
    ],
    "major_projects": [
      {
        "action": "Clarify Character Arc Need",
        "effort": "High",
        "impact": "High",
        "priority_score": 1.0,
        "success_metric": "Hero's Want and Need clearly in conflict; Self-Revelation earned",
        "category": "Character Arc Depth",
        "estimated_timeframe": "2-3 weeks",
        "dependencies": [
          "Read Truby's Anatomy of Story chapters on Weakness and Need"
        ],
        "rationale": "Strong character arcs are the #1 predictor of emotional engagement",
        "how_to": "Identify protagonist's fundamental flaw, then define the psychological truth that contradicts it"
      }
    ],
    "long_term": [
      {
        "action": "Enhance Dialogue Voice",
        "effort": "Medium",
        "impact": "Medium",
        "priority_score": 0.5,
        "success_metric": "Each character has distinct voice; subtext in key scenes",
        "category": "Dialogue/Voice",
        "estimated_timeframe": "3-4 weeks",
        "rationale": "Distinctive dialogue creates memorable characters"
      }
    ]
  }
}
```

---

### 6. Sources Cited

```yaml
sources_cited:
  - name: string                        # Required: Framework/source name
    citation: string                    # Required: Academic or professional citation
    type: string                        # Required: "framework", "methodology", "research"
    url: string                         # Optional: Link to source

    # Optional metadata
    author: string                      # Optional: Author name
    year: integer                       # Optional: Publication year
    venue: string                       # Optional: Publisher/journal
    doi: string                         # Optional: DOI for academic sources

    application: string                 # Optional: How this source was applied
    confidence: string                  # Optional: Confidence in this source
```

**Example**:
```json
{
  "sources_cited": [
    {
      "name": "Save the Cat beat sheet",
      "citation": "Blake Snyder, Save the Cat! (2005), Michael Wiese Productions",
      "type": "framework",
      "url": "https://savethecat.com",
      "author": "Blake Snyder",
      "year": 2005,
      "venue": "Michael Wiese Productions",
      "application": "Used for three-act structure mapping and beat identification",
      "confidence": "High"
    },
    {
      "name": "Hero's Journey (Monomyth)",
      "citation": "Joseph Campbell, The Hero with a Thousand Faces (1949), Pantheon",
      "type": "framework",
      "url": "https://www.jstor.org/stable/1874640",
      "author": "Joseph Campbell",
      "year": 1949,
      "venue": "Pantheon",
      "application": "Used for mythic arc analysis and character transformation stages",
      "confidence": "High"
    },
    {
      "name": "Character Arc Theory",
      "citation": "John Truby, The Anatomy of Story (2007), Farrar, Straus and Giroux",
      "type": "framework",
      "url": "https://www.worldcat.org/title/Anatomy-of-story/oclc/123456",
      "author": "John Truby",
      "year": 2007,
      "venue": "Farrar, Straus and Giroux",
      "application": "Used for character psychology analysis (Weakness, Need, Want, Ghost)",
      "confidence": "High"
    }
  ]
}
```

---

### 7. Quality Validation

```yaml
quality_validation:
  overall_passed: boolean               # Required: Did all blocking gates pass?
  confidence_level: string              # Required: "High", "Medium", "Low"

  quality_gates: array[QualityGate]    # Required: All gates checked

  blocking_issues: array[string]        # Optional: Issues preventing output
  warnings: array[string]               # Optional: Non-blocking issues

  unknowns: array[string]               # Optional: Unknowns that require clarification
  limitations: array[string]           # Optional: Analysis limitations stated

QualityGate:
  name: string                          # Required: Gate name
  passed: boolean                       # Required: Pass/fail
  blocking: boolean                     # Required: Does failure block output?
  evidence: string                      # Required: Explanation of result
```

**Standard Quality Gates** (all skills must implement):

| Gate Name | Description | Blocking |
|------------|-------------|-----------|
| framework_cited | At least one named framework cited | Yes |
| dimensions_scored | All dimensions have scores | Yes |
| evidence_provided | All scores have evidence | Yes |
| roadmap_measurable | All roadmap items have success metrics | Yes |
| no_silent_assumptions | Unknowns explicitly surfaced | Yes |
| degraded_mode_signalled | Offline mode acknowledged | No |

**Example**:
```json
{
  "quality_validation": {
    "overall_passed": true,
    "confidence_level": "High",
    "quality_gates": [
      {
        "name": "framework_cited",
        "passed": true,
        "blocking": true,
        "evidence": "3 frameworks cited: Save the Cat, Hero's Journey, Character Arc Theory"
      },
      {
        "name": "dimensions_scored",
        "passed": true,
        "blocking": true,
        "evidence": "All 8 dimensions scored with 0-100 values"
      },
      {
        "name": "evidence_provided",
        "passed": true,
        "blocking": true,
        "evidence": "Each dimension score includes evidence/justification"
      },
      {
        "name": "roadmap_measurable",
        "passed": true,
        "blocking": true,
        "evidence": "5 roadmap items, all with effort, impact, and success metric"
      },
      {
        "name": "no_silent_assumptions",
        "passed": true,
        "blocking": true,
        "evidence": "No unknowns detected; all analysis grounded in provided text"
      },
      {
        "name": "degraded_mode_signalled",
        "passed": true,
        "blocking": false,
        "evidence": "Not applicable (online mode)"
      }
    ],
    "blocking_issues": [],
    "warnings": [
      "Dialogue/Voice dimension scored based on limited dialogue samples"
    ],
    "unknowns": [],
    "limitations": [
      "Analysis based on provided text only; no external context",
      "Genre obligations assessed for drama; may not apply if story is different genre"
    ]
  }
}
```

---

## Markdown Output Format

### Structure

```markdown
# [Skill Name] Analysis Report

**Generated**: [timestamp]
**Analysis Mode**: [full/targeted/comparison]
**Confidence**: [High/Medium/Low]

---

## Executive Summary

**Overall Score**: [value]/100 ([band])

### Top Findings
1. [Finding 1]
2. [Finding 2]
3. [Finding 3]

### Overall Assessment
[2-3 sentence summary]

---

## Scorecard

| Dimension | Score | Band | Evidence |
|-----------|-------|------|----------|
| [Dimension] | [score] | [band] | [evidence] |
| ... | ... | ... | ... |

---

## Detailed Findings

### [Dimension 1]

**Score**: [score]/100 ([band])

**Analysis**
[Detailed analysis text]

**Framework References**
- [Framework 1]
- [Framework 2]

**Recommendations**
- [Recommendation 1]
- [Recommendation 2]

---

## Prioritized Improvement Roadmap

### Quick Wins
- **[Action]**
  - Effort: [Low/Medium/High]
  - Impact: [Low/Medium/High]
  - Success Metric: [metric]

### Major Projects
[Same format]

### Long-term
[Same format]

---

## Sources & Frameworks Cited

1. **[Framework Name]** — [Citation]
2. **[Framework Name]** — [Citation]

---

## Quality Validation

**Overall**: ✅ All quality gates passed

**Quality Gates**:
- ✅ framework_cited: [evidence]
- ✅ dimensions_scored: [evidence]
- ...

**Confidence Level**: [High/Medium/Low]
**Limitations**: [list if any]
```

---

## JSON Output Format

JSON output follows the exact schema defined above. Example:

```json
{
  "skill_output": {
    "metadata": { ... },
    "executive_summary": { ... },
    "scorecard": [ ... ],
    "detailed_findings": [ ... ],
    "prioritized_roadmap": { ... },
    "sources_cited": [ ... ],
    "quality_validation": { ... }
  }
}
```

---

## Validation Rules

### Required Fields (Must be present)

- `metadata` with all required subfields
- `executive_summary.overall_score.value`
- `executive_summary.overall_score.band`
- `executive_summary.top_findings` (exactly 3 items)
- `scorecard` array (all dimensions present)
- `detailed_findings` array (all dimensions present)
- `prioritized_roadmap` (all 3 categories present)
- `sources_cited` array (at least 1 item)
- `quality_validation.quality_gates` array

### Value Constraints

- `score` values must be 0-100 (inclusive)
- `weight` values must be 0.0-1.0 (inclusive)
- `weighted_score` = score × weight (must match)
- `band` must be one of: Exceptional, Strong, Adequate, Weak, Failed
- `effort` must be one of: Low, Medium, High
- `impact` must be one of: Low, Medium, High
- `timestamp` must be valid ISO 8601 datetime

### Consistency Rules

- `scorecard` and `detailed_findings` must have matching dimension sets
- `overall_score.value` must equal sum of all `weighted_score` values
- `top_findings` must be reflected in `detailed_findings`
- `roadmap` items with high `priority_score` must appear in higher-priority categories
- `quality_validation.overall_passed` = true only if all blocking gates passed

---

## Error Handling

### Invalid Input Response

If input is invalid (e.g., incomplete artifact), return:

```json
{
  "skill_output": {
    "metadata": {
      "error": true,
      "error_type": "invalid_input",
      "error_message": "Required information missing",
      "missing_fields": ["full_text", "protagonist_details", "stakes"]
    },
    "quality_validation": {
      "overall_passed": false,
      "blocking_issues": [
        "Cannot analyze without complete artifact text"
      ]
    }
  }
}
```

### Degraded Mode Response

If operating in degraded mode (offline), return:

```json
{
  "skill_output": {
    "metadata": {
      "degraded_mode": true,
      "confidence_level": "Medium"
    },
    "quality_validation": {
      "warnings": [
        "Operating in offline mode using cached knowledge base",
        "Unable to verify against current external sources"
      ]
    }
  }
}
```

---

## Implementation Checklist

For each skill in the cluster:

- [ ] Output includes all required fields
- [ ] All value constraints satisfied
- [ ] All consistency rules validated
- [ ] Quality gates implemented and blocking
- [ ] Error handling documented
- [ ] Degraded mode signalled
- [ ] Both Markdown and JSON formats supported
- [ ] Example outputs provided
- [ ] Schema validation test included

---

**End of Standardized Output Schema**

*Last updated: 2026-07-01*
*Version: 1.0.0*
*Schema Owner: design-creative-media cluster*
