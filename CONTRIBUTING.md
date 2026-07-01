# Contributing to Plot/Screenplay Structure Analyzer

Thank you for your interest in contributing! This document provides guidelines for contributing to the Plot/Screenplay Structure Analyzer skill.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Workflow](#development-workflow)
4. [Contribution Areas](#contribution-areas)
5. [Coding Standards](#coding-standards)
6. [Testing Requirements](#testing-requirements)
7. [Documentation Standards](#documentation-standards)
8. [Pull Request Process](#pull-request-process)

---

## Code of Conduct

### Our Pledge

We are committed to making this project a welcoming and inclusive space for all contributors. We value:

- **Respect**: Treat all contributors with dignity and respect
- **Collaboration**: Work together constructively
- **Inclusivity**: Welcome diverse perspectives and backgrounds
- **Quality**: Maintain high standards for the project

### Standards

- Use inclusive and welcoming language
- Be respectful of differing viewpoints and experiences
- Gracefully accept constructive criticism
- Focus on what is best for the community
- Show empathy towards other community members

### Reporting Issues

If you witness or experience behavior that violates these standards, please contact the maintainers at conduct@yourorg.example.com.

---

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Git
- Familiarity with narrative structure (helpful but not required)
- Basic understanding of Markdown and YAML

### Initial Setup

```bash
# 1. Fork and clone the repository
git clone https://github.com/YOUR_USERNAME/plot-screenplay-structure-analyzer.git
cd plot-screenplay-structure-analyzer

# 2. Create a virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run tests to verify setup
python tests/test_executor.py

# 5. Create a feature branch
git checkout -b feature/your-feature-name
```

### Recommended Tools

- **IDE**: VS Code with Python extension
- **Linting**: pylint, black
- **Testing**: pytest (if extending test suite)
- **Documentation**: Markdown editor

---

## Development Workflow

### 1. Choose an Issue

- Browse [GitHub Issues](https://github.com/yourorg/plot-screenplay-structure-analyzer/issues)
- Look for `good first issue` label if you're new
- Comment on the issue to indicate you're working on it
- Assign the issue to yourself if possible

### 2. Create a Branch

```bash
# Naming convention:
# feature/    - New features
# bugfix/     - Bug fixes
# docs/       - Documentation
# test/       - Test improvements
# refactor/   - Code refactoring

git checkout -b feature/add-new-framework
```

### 3. Make Changes

- Write code following [Coding Standards](#coding-standards)
- Add tests following [Testing Requirements](#testing-requirements)
- Update documentation following [Documentation Standards](#documentation-standards)
- Commit frequently with clear messages

### 4. Test Your Changes

```bash
# Run full test suite
python tests/test_executor.py

# Run specific scenario
python tests/test_executor.py --scenario 1

# Verbose output for debugging
python tests/test_executor.py --verbose
```

### 5. Submit Pull Request

- Push your branch to your fork
- Create a pull request with clear description
- Link to related issue
- Address review feedback

---

## Contribution Areas

We welcome contributions in these areas:

### 1. Framework Expansion

Add new narrative frameworks to the knowledge base:

**Files to modify**:
- `SECOND-KNOWLEDGE-BRAIN.md` — Add framework documentation
- `skills/sub-evaluation-framework-selector.md` — Include in selection logic

**Requirements**:
- Framework must be citable (academic or professional source)
- Include author, year, and citation
- Provide checklist of quality criteria
- Explain how framework differs from existing ones

**Example PR**:
```
Title: Add Kishōtenketsu Framework
Description: Adds the four-act East Asian structure (Introduction, Development, Twist, Conclusion)
to the framework selector and knowledge base.
```

---

### 2. Genre Obligations

Expand genre-specific obligation checklists:

**Files to modify**:
- `SECOND-KNOWLEDGE-BRAIN.md` — Add genre under "Genre Obligations"
- `skills/sub-scoring-engine.md` — Update scoring rubric

**Genres needed**:
- Horror (partially complete)
- Science Fiction (partially complete)
- Fantasy (partially complete)
- Western
- Musical
- Crime/Noir
- Young Adult
- Literary Fiction

**Requirements**:
- List 5-7 obligatory scenes/conventions
- Define core promise to audience
- Identify common weaknesses
- Provide examples

---

### 3. Test Scenarios

Add comprehensive test scenarios:

**Files to modify**:
- `tests/test-scenarios.md` — Add scenario documentation
- `tests/test_executor.py` — Add scenario implementation

**Scenario types needed**:
- Additional edge cases
- Cross-domain scenarios (e.g., novel adaptation to screenplay)
- International narrative structures
- Genre-specific scenarios

**Requirements**:
- Follow scenario template
- Include sample input data
- Define expected outputs
- Specify quality gates

---

### 4. Documentation

Improve project documentation:

**Files to modify**:
- `README.md` — Overview, usage, examples
- `CONTRIBUTING.md` — This file
- `CLAUDE.md` — Project-specific instructions
- New guide files in `docs/` directory

**Documentation types**:
- User guides (how to use specific features)
- Developer guides (how to extend the skill)
- Framework guides (how specific frameworks work)
- Troubleshooting guides

**Requirements**:
- Clear, concise language
- Examples where helpful
- Screenshots for UI features
- Code blocks properly formatted

---

### 5. Tooling

Improve supporting tools:

**Files to modify**:
- `tools/knowledge_updater.py` — Knowledge base crawler
- `tests/test_executor.py` — Test execution framework

**Improvements welcomed**:
- Performance optimizations
- Additional export formats
- Better error handling
- Enhanced logging

**Requirements**:
- Maintain backward compatibility
- Add tests for new features
- Update docstrings

---

### 6. Bug Fixes

Fix reported bugs:

**Process**:
1. Reproduce the bug
2. Add failing test case
3. Fix the bug
4. Verify test passes
5. Ensure no regressions

**Requirements**:
- Link to issue report
- Explain root cause
- Include test case
- Document fix

---

## Coding Standards

### Python Code

**Style**:
- Follow PEP 8
- Use `black` for formatting (88 character line length)
- Use `pylint` for linting (minimum score 8.0/10)
- Type hints required for all functions

**Example**:
```python
from typing import List, Dict, Optional

def calculate_dimension_score(
    dimension: str,
    evidence: List[str],
    framework: str
) -> Optional[Dict[str, any]]:
    """Calculate score for a single dimension.

    Args:
        dimension: Name of dimension to score
        evidence: List of evidence items
        framework: Framework name for citation

    Returns:
        Score dictionary with 'value', 'band', 'evidence' keys,
        or None if insufficient evidence.
    """
    if not evidence:
        return None

    # Implementation here
    return {"value": 75, "band": "Strong", "evidence": evidence[0]}
```

**Naming Conventions**:
- Functions/variables: `snake_case`
- Classes: `PascalCase`
- Constants: `UPPER_SNAKE_CASE`
- Private: `_leading_underscore`

---

### Markdown Documentation

**Style**:
- Use ATX-style headers (`#` not `===`)
- Maximum 3 nested levels
- Code blocks with language tags
- Link references for repeated URLs

**Example**:
```markdown
# Header Level 1

## Header Level 2

### Header Level 3

Regular paragraph with **bold** and *italic* text.

Code block:

```python
def example():
    pass
```

[Link text](https://example.com)
```

---

### YAML Frontmatter

**Style**:
- Use YAML frontmatter in skill files
- Required fields: `name`, `description`
- Optional fields: `version`, `author`

**Example**:
```yaml
---
name: sub-scoring-engine
description: Multi-dimensional scoring of the story against the selected framework.
version: 1.0.0
author: Plot/Screenplay Structure Analyzer Team
---
```

---

## Testing Requirements

### Test Coverage

- All new features must include tests
- Maintain 100% pass rate on existing tests
- Add at least one test scenario per new framework

### Test Categories

1. **Unit Tests** (future) — Test individual functions
2. **Integration Tests** — Test sub-skill interactions
3. **Scenario Tests** — Test end-to-end workflows

### Running Tests

```bash
# Full test suite
python tests/test_executor.py

# Specific scenario
python tests/test_executor.py --scenario 1

# Verbose mode
python tests/test_executor.py --verbose

# Export reports
python tests/test_executor.py --export all
```

### Test Quality Standards

- Each test must have clear pass/fail criteria
- Include sample input data
- Define expected output
- Specify quality gates to check

---

## Documentation Standards

### Skill Files

Each skill file must include:

**Required Sections**:
1. YAML frontmatter (`name`, `description`)
2. Role & Persona
3. Inputs
4. Workflow (harness flow)
5. Outputs
6. Tools
7. Quality Gates

**Optional Sections**:
- Notes
- Examples
- Framework References

### README Sections

When updating README.md, maintain:

- Overview section
- Features table
- Installation instructions
- Usage examples
- Architecture diagram
- Contributing link
- License badge

### Code Comments

- **DO** comment on "why" (non-obvious reasoning)
- **DON'T** comment on "what" (code should be self-documenting)
- **DO** comment framework citations
- **DON'T** comment obvious operations

**Example**:
```python
# GOOD: Explains why
# Using Truby's framework here because it explicitly separates Want from Need,
# which is essential for character arc depth analysis.

# BAD: States what
# This calculates the score. (Obviously)
```

---

## Pull Request Process

### PR Title Format

```
[type]: brief description

Types:
- feat: New feature
- fix: Bug fix
- docs: Documentation change
- test: Test improvement
- refactor: Code refactoring
- chore: Maintenance task
```

**Examples**:
- `feat: add Kishōtenketsu framework`
- `fix: correct dimension weight calculation`
- `docs: update README installation steps`

### PR Description Template

```markdown
## Summary
[Brief description of changes]

## Related Issue
Fixes #123
Related to #45

## Changes Made
- [ ] Framework added to knowledge base
- [ ] Tests updated (all passing)
- [ ] Documentation updated
- [ ] Type hints added

## Testing
- [ ] All existing tests pass
- [ ] New test scenario added (if applicable)
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No new warnings generated
```

### Review Process

1. **Automated Checks**
   - All tests must pass
   - Code must be formatted (black)
   - No new linting warnings

2. **Code Review**
   - At least one maintainer approval required
   - Address all review comments
   - Squash commits if requested

3. **Merge**
   - Maintainer squashes and merges
   - Branch deleted after merge
   - Issue closed

---

## Getting Help

### Resources

- [Documentation](README.md#documentation)
- [Existing Issues](https://github.com/yourorg/plot-screenplay-structure-analyzer/issues)
- [Discussions](https://github.com/yourorg/plot-screenplay-structure-analyzer/discussions)

### Contact

- **Email**: contributors@yourorg.example.com
- **Discord**: [server link]
- **Office Hours**: [schedule]

---

## Recognition

Contributors will be recognized in:

- `CONTRIBUTORS.md` file
- Release notes
- README acknowledgments

### Contributor Tiers

- **Contributor** — 1+ merged PRs
- **Collaborator** — 5+ merged PRs
- **Maintainer** — Appointed by project leads

---

## License

By contributing, you agree that your contributions will be licensed under the [MIT License](LICENSE).

---

**Thank you for contributing to Plot/Screenplay Structure Analyzer!**

*Last updated: 2026-07-01*
