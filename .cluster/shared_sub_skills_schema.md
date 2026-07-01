# Shared Sub-Skills Schema — design-creative-media Cluster

> **Cluster-wide standardization document** — Defines shared sub-skills, output schemas,
> and integration patterns for skills within the design-creative-media cluster.
>
> Skills in this cluster: plot-screenplay-structure-analyzer, [others to be added]

---

## Cluster Configuration

**Cluster ID**: `design-creative-media`
**Cluster Version**: 1.0.0
**Last Updated**: 2026-07-01

### Member Skills

| Skill ID | Skill Name | Version | Status |
|----------|------------|---------|--------|
| 104 | plot-screenplay-structure-analyzer | 1.0.0 | ✅ Production Ready |
| TBD | [future skill] | - | 🚧 Planned |
| TBD | [future skill] | - | 🚧 Planned |

---

## Shared Sub-Skills

Sub-skills in this section are designed for reuse across cluster members. Each skill
can implement and extend these sub-skills for their specific domain while maintaining
consistent interfaces.

### 1. Shared Evaluation Framework Selector

**Purpose**: Select governing standards/frameworks for evaluation in any creative domain.

**Interface**:
```yaml
name: shared-evaluation-framework-selector
description: Select the governing standards/frameworks for evaluation in any creative domain.

inputs:
  artifact_metadata:
    type: object
    required: true
    description: Metadata about the artifact being evaluated (type, genre, medium, etc.)
  sub_domain:
    type: string
    required: true
    description: Specific sub-domain within the skill's domain

outputs:
  selected_frameworks:
    type: array
    items:
      type: object
      properties:
        name:
          type: string
          description: Framework name (e.g., "Save the Cat beat sheet")
        citation:
          type: string
          description: Academic/professional citation
        checklist:
          type: array
          items:
            type: string
          description: Quality criteria implied by this framework

quality_gate:
  condition: at_least_one_framework_selected
  description: At least one named framework selected with citation and mapped checklist
```

**Implementations**:
- `plot-screenplay-structure-analyzer` → `sub-evaluation-framework-selector`
  - Frameworks: Save the Cat, Hero's Journey, Truby Character Arc, Story Grid

**Reuse Pattern**:
```markdown
When adding a new skill to this cluster:

1. Create `skills/sub-evaluation-framework-selector.md`
2. List 3-5 domain-relevant frameworks with citations
3. Define checklist items for each framework
4. Implement selection logic based on artifact metadata
5. Ensure output matches shared schema above
```

---

### 2. Shared Scoring Engine

**Purpose**: Multi-dimensional scoring with evidence-based justification.

**Interface**:
```yaml
name: shared-scoring-engine
description: Multi-dimensional scoring with evidence-based justification.

inputs:
  normalized_profile:
    type: object
    required: true
    description: Artifact profile with relevant features extracted
  selected_framework:
    type: object
    required: true
    description: Framework and rubric selected for evaluation
  dimensions:
    type: array
    required: true
    items:
      type: object
      properties:
        name:
          type: string
        weight:
          type: number
          description: Weight in overall score (0.0 to 1.0)
    description: Dimensions to score

outputs:
  dimension_scores:
    type: array
    items:
      type: object
      properties:
        dimension:
          type: string
        score:
          type: number
          description: Score 0-100
        evidence:
          type: string
          description: One-line evidence/justification
        strengths:
          type: array
          items:
            type: string
        weaknesses:
          type: array
          items:
            type: string
  overall_score:
    type: object
    properties:
      weighted:
        type: number
      band:
        type: string
        description: Exceptional, Strong, Adequate, Weak, Failed

quality_gate:
  condition: all_dimensions_scored
  description: Every dimension has numeric score AND evidence; no unscored dimension
```

**Standard Dimensions Pattern**:
```yaml
# Every cluster skill should define 6-10 dimensions
# Each dimension should have: name, weight (sum to 1.0), scoring rubric

example_dimensions:
  - name: "Premise & Stakes"
    weight: 0.15
    rubric: "How compelling is the core concept?"
  - name: "Structure"
    weight: 0.20
    rubric: "How well does it follow structural principles?"
```

**Implementations**:
- `plot-screenplay-structure-analyzer` → `sub-scoring-engine`
  - 8 dimensions: Premise & Stakes, Structure, Character Arc, Conflict, Pacing, Theme, Dialogue, Genre

---

### 3. Shared Improvement Roadmap Generator

**Purpose**: Convert weaknesses into prioritized, measurable action items.

**Interface**:
```yaml
name: shared-improvement-roadmap-generator
description: Convert weaknesses into prioritized, measurable action items.

inputs:
  scored_weaknesses:
    type: array
    required: true
    items:
      type: object
      properties:
        dimension:
          type: string
        score:
          type: number
        issues:
          type: array
          items:
            type: string
  user_constraints:
    type: object
    properties:
      time:
        type: string
        description: "quick wins", "major projects", "long-term"
      resources:
        type: string
      focus:
        type: string

outputs:
  roadmap:
    type: object
    properties:
      quick_wins:
        type: array
        items:
          $ref: "#/definitions/roadmap_item"
      major_projects:
        type: array
        items:
          $ref: "#/definitions/roadmap_item"
      long_term:
        type: array
        items:
          $ref: "#/definitions/roadmap_item"

definitions:
  roadmap_item:
    type: object
    required:
      - action
      - effort
      - impact
      - success_metric
    properties:
      action:
        type: string
        description: What to do (imperative verb phrase)
      effort:
        type: string
        enum: [Low, Medium, High]
      impact:
        type: string
        enum: [Low, Medium, High]
      success_metric:
        type: string
        description: Measurable criterion for completion

quality_gate:
  condition: all_items_measurable
  description: Every recommendation has effort, impact, and measurable success metric
```

**Prioritization Logic**:
```python
# Shared logic for roadmap prioritization
def prioritize_roadmap_item(item):
    """
    Priority = (Impact / Effort) × Urgency

    High impact + Low effort = Quick Win (Priority 1)
    High impact + High effort = Major Project (Priority 2)
    Low impact + Low/Medium effort = Backlog (Priority 3)
    """
    impact_score = {"Low": 1, "Medium": 2, "High": 3}[item.impact]
    effort_score = {"Low": 1, "Medium": 2, "High": 3}[item.effort]

    priority_value = (impact_score / effort_score)

    if priority_value >= 2.0:
        return "quick_wins"
    elif priority_value >= 1.0:
        return "major_projects"
    else:
        return "long_term"
```

**Implementations**:
- `plot-screenplay-structure-analyzer` → `sub-improvement-roadmap`

---

### 4. Shared Quality Gate Validator

**Purpose**: Validate all quality gates pass before output generation.

**Interface**:
```yaml
name: shared-quality-gate-validator
description: Validate all quality gates pass before output generation.

inputs:
  evaluation_output:
    type: object
    required: true
    description: Complete evaluation output to validate
  quality_gates:
    type: array
    required: true
    items:
      type: object
      properties:
        name:
          type: string
        condition:
          type: string
          description: Python expression or validation rule
        description:
          type: string

outputs:
  validation_result:
    type: object
    properties:
      passed:
        type: boolean
      gates:
        type: array
        items:
          type: object
          properties:
            name:
              type: string
            passed:
              type: boolean
            evidence:
              type: string
      blocking_issues:
        type: array
        items:
          type: string
        description: Issues that must be resolved before output

quality_gate:
  condition: no_blocking_issues
  description: All blocking quality gates must pass
```

**Standard Quality Gates** (recommended for all cluster skills):
```yaml
standard_quality_gates:
  - name: framework_cited
    condition: "len(output.frameworks) > 0"
    description: At least one named framework cited
    blocking: true

  - name: dimensions_scored
    condition: "all(d.score is not None for d in output.dimensions)"
    description: All dimensions have scores
    blocking: true

  - name: evidence_provided
    condition: "all(d.evidence for d in output.dimensions)"
    description: All scores have evidence
    blocking: true

  - name: roadmap_measurable
    condition: "all(item.success_metric for item in output.roadmap)"
    description: All roadmap items measurable
    blocking: true

  - name: no_silent_assumptions
    condition: "len(output.unknowns) == 0 or output.unknowns_explicit"
    description: Unknowns explicitly surfaced
    blocking: true
```

---

## Standardized Output Schema

All cluster skills should output in the following standardized format:

```yaml
skill_output:
  metadata:
    skill_id: integer
    skill_name: string
    skill_version: string
    cluster_id: string
    timestamp: string  # ISO 8601

  executive_summary:
    overall_score:
      value: number  # 0-100
      band: string  # Exceptional, Strong, Adequate, Weak, Failed
    top_findings:
      type: array
      items:
        type: string
      description: Top 3 highest-leverage findings
    overall_assessment: string  # 2-3 sentence summary

  scorecard:
    type: array
    items:
      type: object
      properties:
        dimension:
          type: string
        score:
          type: number
          description: 0-100
        band:
          type: string
        evidence:
          type: string
          description: One-line justification
        strengths:
          type: array
          items:
            type: string
        weaknesses:
          type: array
          items:
            type: string

  detailed_findings:
    type: array
    items:
      type: object
      properties:
        dimension:
          type: string
        analysis:
          type: string
        framework_references:
          type: array
          items:
            type: string
        specific_recommendations:
          type: array
          items:
            type: string

  prioritized_roadmap:
    quick_wins:
      type: array
      items:
        $ref: "#/definitions/roadmap_item"
    major_projects:
      type: array
      items:
        $ref: "#/definitions/roadmap_item"
    long_term:
      type: array
      items:
        $ref: "#/definitions/roadmap_item"

  sources_cited:
    type: array
    items:
      type: object
      properties:
        name:
          type: string
        citation:
          type: string
        url:
          type: string

  metadata_quality:
    quality_gates_passed:
      type: array
      items:
        type: string
    quality_gates_failed:
      type: array
      items:
        type: string
    unknowns:
      type: array
      items:
        type: string
    limitations:
      type: array
      items:
        type: string
    confidence_level:
      type: string
      enum: [High, Medium, Low]
```

---

## Integration Checklist

For new skills joining the `design-creative-media` cluster:

- [ ] Implement `sub-evaluation-framework-selector` with shared schema
- [ ] Implement `sub-scoring-engine` with 6-10 dimensions
- [ ] Implement `sub-improvement-roadmap-generator` with measurable items
- [ ] Implement `sub-quality-gate-validator` with standard gates
- [ ] Output follows standardized output schema
- [ ] Dimensions sum to weight of 1.0
- [ ] All frameworks have academic/professional citations
- [ ] Quality gates are blocking (fail-fast on violations)
- [ ] Unknowns are explicitly surfaced
- [ ] Degraded mode is signalled when external sources unavailable

---

## Cluster-Level Quality Gates

These gates must pass at the cluster level (across all skills):

1. **Schema Compliance**: All outputs follow standardized schema
2. **Citation Authority**: All frameworks citable from authoritative sources
3. **Measurement Capability**: All recommendations have success metrics
4. **Cross-Skill Reusability**: At least one sub-skill reused from/to sibling skill
5. **Documentation**: All shared sub-skills documented in cluster schema

---

## Future Cluster Skills (Planned)

Skills planned for the `design-creative-media` cluster:

### Character-Dialog-Analyzer
**ID**: TBD
**Purpose**: Analyze dialogue quality, character voice, and conversation dynamics
**Shared Sub-Skills**:
- Evaluation Framework Selector (dialogue theory frameworks)
- Scoring Engine (dialogue dimensions: voice, subtext, pacing, etc.)
- Improvement Roadmap Generator (dialogue enhancement)

### Visual-Story-Board-Validator
**ID**: TBD
**Purpose**: Validate visual storytelling in comic/graphic novel formats
**Shared Sub-Skills**:
- Evaluation Framework Selector (visual narrative frameworks)
- Scoring Engine (visual dimensions: panel flow, visual clarity, etc.)
- Improvement Roadmap Generator (visual storytelling enhancements)

### Game-Narrative-Structurer
**ID**: TBD
**Purpose**: Analyze and improve narrative design in video games
**Shared Sub-Skills**:
- Evaluation Framework Selector (interactive narrative frameworks)
- Scoring Engine (game-specific dimensions: agency, branching, etc.)
- Improvement Roadmap Generator (narrative design improvements)

---

## Cluster Maintenance

**Schema Owner**: `design-creative-media` cluster maintainers
**Update Frequency**: When new skills join or schema needs revision
**Backward Compatibility**: Maintain backward compatibility for at least 2 major versions

---

**End of Shared Sub-Skills Schema**

*Last updated: 2026-07-01*
*Version: 1.0.0*
