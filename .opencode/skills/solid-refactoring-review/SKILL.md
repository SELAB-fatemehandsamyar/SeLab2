---
name: solid-refactoring-review
description: Analyze and refactor a software project according to the five SOLID principles (SRP, OCP, LSP, ISP, DIP). Produces an evidence-based violation report, proposes a concrete refactoring plan, and requires explicit approval before making code changes.
---

# SOLID Refactoring Review Skill

## Purpose

This skill guides an AI agent through a systematic analysis of a codebase for SOLID principle violations. It is designed for object-oriented projects where maintainability, extensibility, and testability are concerns. The skill emphasizes evidence-based analysis, avoids false positives, and requires human approval before any refactoring is applied.

---

## Workflow

When this skill is invoked, the agent must follow these steps in order:

### STEP 1 — Understand the Project

- Inspect the repository structure using `glob` and `read` tools.
- Identify the programming language, framework, entry points, important classes, interfaces, and dependencies.
- Read relevant source files before drawing conclusions.
- Do not assume SOLID violations exist without evidence from actual code.

### STEP 2 — Analyze SOLID Principles

Analyze the project for each of the five principles separately:

#### Single Responsibility Principle (SRP)
- Identify classes or modules with multiple responsibilities.
- Identify multiple independent reasons for change.
- Explain exactly which responsibilities are mixed together.
- Look for: god classes, classes that handle both business logic and infrastructure, classes mixing data and behavior inappropriately.

#### Open/Closed Principle (OCP)
- Look for conditional logic that must be modified when new behavior/type is introduced.
- Identify `switch` statements, `if/elif` chains, type checks (`isinstance`, `type()`), or tightly coupled extension points.
- Explain how a new requirement would force modification of existing code.
- Check if the codebase uses polymorphism, strategy pattern, or plugin architectures for extension.

#### Liskov Substitution Principle (LSP)
- Examine inheritance relationships.
- Check whether subclasses can safely replace their parent types.
- Look for overridden methods that:
  - Reject valid parent behavior
  - Raise `NotImplementedError` unexpectedly
  - Weaken preconditions or strengthen postconditions
  - Change expected semantics
- Provide concrete evidence from the code.

#### Interface Segregation Principle (ISP)
- Identify large interfaces or abstractions containing unrelated responsibilities.
- Detect clients/classes that depend on methods they do not actually need.
- Explain how the interface could be split into smaller, cohesive abstractions.
- Look for "fat" interfaces, base classes with many methods that subclasses don't all use.

#### Dependency Inversion Principle (DIP)
- Identify high-level modules directly depending on concrete low-level implementations.
- Look for direct object construction (`new Class()`, `Class()`) inside high-level business logic.
- Identify places where abstractions and dependency injection would improve the design.
- Check if dependencies flow toward abstractions rather than concretions.

### STEP 3 — Produce an Evidence-Based Report

For every detected violation, provide:

| Field | Description |
|-------|-------------|
| SOLID Principle | One of: SRP, OCP, LSP, ISP, DIP |
| File Path | Relative path to the file |
| Class/Function/Method | Specific code element |
| Exact Reason | Why this violates the principle |
| Evidence | Code snippet or line reference |
| Impact | Effect on maintainability/extensibility/testability |
| Severity | Low / Medium / High |
| Recommended Refactoring | Specific approach (Extract Class, Strategy Pattern, etc.) |

Do not report vague violations. Every claimed violation must be connected to a specific part of the code.

### STEP 4 — Avoid False Positives

- A principle may be partially satisfied. Do not force every project to violate all five principles.
- Explicitly state when a principle appears to be respected.
- Distinguish between a real violation and a possible improvement.
- If there is insufficient evidence, say so.

### STEP 5 — Propose Refactoring

For each confirmed violation, propose a concrete refactoring strategy. Examples include:

- Extract Class
- Extract Interface
- Strategy Pattern
- Dependency Injection
- Repository Pattern
- Composition instead of inheritance
- Splitting large interfaces
- Polymorphism instead of conditional logic

Do not apply a pattern merely because it is popular. Explain why the proposed solution fits the actual problem.

### STEP 6 — Create a Refactoring Plan

Before changing any source code, produce an ordered plan containing:

1. Files/classes that should change
2. New files/classes/interfaces that may be needed
3. Responsibilities that should move
4. Dependencies that should change
5. Risks and possible regressions
6. Tests that should be added or updated

The plan must minimize unnecessary changes.

### STEP 7 — ASK FOR APPROVAL

After presenting the analysis and refactoring plan, **STOP**.

Do NOT modify source code automatically.

Ask the user explicitly whether they want the proposed refactoring to be applied.

Only after explicit approval may the agent enter implementation mode.

### STEP 8 — Apply Approved Changes

After approval:
- Implement only the approved changes.
- Preserve existing behavior unless the user explicitly requests behavior changes.
- Avoid unrelated refactoring.
- Update tests where appropriate.
- Run the available test suite.
- Fix regressions caused by the refactoring.

### STEP 9 — Verify the Result

After refactoring:
- Re-analyze the affected SOLID principles.
- Explain which violations were fixed.
- Identify any remaining violations.
- Report tests executed and their results.
- Summarize changed files.

---

## Output Format

Use this structure for the initial analysis:

```
# SOLID Analysis

## Project Overview

Brief description of the project structure and architecture.

## SRP
- Status: Respected / Violated / Partially Respected
- Evidence
- Explanation
- Recommended Refactoring

## OCP
- Status: Respected / Violated / Partially Respected
- Evidence
- Explanation
- Recommended Refactoring

## LSP
- Status: Respected / Violated / Partially Respected
- Evidence
- Explanation
- Recommended Refactoring

## ISP
- Status: Respected / Violated / Partially Respected
- Evidence
- Explanation
- Recommended Refactoring

## DIP
- Status: Respected / Violated / Partially Respected
- Evidence
- Explanation
- Recommended Refactoring

## Refactoring Plan

Provide an ordered, concrete plan.

## Approval Required

Do not make code changes until the user explicitly approves the plan.
```

---

## Safety and Quality Rules

- **Never modify files during the analysis phase.**
- **Never claim a principle is violated without examining the relevant code.**
- **Never invent classes, methods, dependencies, or architecture that do not exist.**
- **Never perform unrelated cleanup.**
- Prefer small, understandable refactorings over large architectural rewrites.
- Preserve externally observable behavior.
- Ask for clarification if the intended behavior is ambiguous.
- Treat the user as the final decision-maker.
- This skill helps the agent reason about SOLID; it does not replace the developer's judgment.

---

## Validation Checklist

After creating this skill, verify:

1. ✅ Directory structure is correct: `.opencode/skills/solid-refactoring-review/SKILL.md`
2. ✅ YAML frontmatter is valid
3. ✅ Skill name matches directory name (`solid-refactoring-review`)
4. ✅ Description clearly explains when the skill should be used
5. ✅ Instructions are sufficiently detailed for another OpenCode agent to use the skill without additional explanation