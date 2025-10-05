# Quick Code Review

The primary goal of this code review is to ensure that all uncommitted changes meet established quality, security, and maintainability standards before they are committed. The review should be thorough but focused, providing clear, actionable feedback.

**Design Philosophy First**: All code must adhere to KISS, Ockham's Razor, YAGNI, DRY, and SRP principles. Violations of these fundamental principles are treated as **Critical issues** that must be fixed before merge.

## Previous review report

Previous review report: $ARGUMENTS

May or may not be added, ignore the previous review if not specified.

## Review Process

1. **Identify Changes**: List all staged and unstaged files. This includes new, modified, and deleted files to understand the full scope of the changes.
2. **Analyze Diffs**: For each modified file, carefully examine the `diff` to pinpoint the specific additions, deletions, and alterations.
3. **Evaluate**: Assess the changes against the "Review Focus Areas" detailed below.
4. **Generate Report**: Synthesize your findings into the "Review Output" format.

---

## Core Design Philosophy

**All code changes must adhere to these fundamental principles. Violations are flagged as Critical issues.**

### 1. KISS - Keep It Simple, Stupid

- Solutions should be straightforward and easy to understand
- Avoid clever tricks that sacrifice clarity
- If code needs extensive comments to explain, it's too complex

**Review Checks:**
- ❌ Overly complex logic (>3 nested levels)
- ❌ Clever one-liners that obscure intent
- ❌ Unnecessary abstractions

### 2. Ockham's Razor - Entities should not be multiplied without necessity

- Every new file, class, function, or abstraction must justify its existence
- Reuse existing patterns and utilities
- Default answer to "should we add this?" is NO unless proven necessary

**Review Checks:**
- ❌ New utilities duplicating existing functionality
- ❌ Files/classes introduced without clear purpose
- ❌ Abstractions without concrete use cases

### 3. YAGNI - You Aren't Gonna Need It

- Only implement what's required RIGHT NOW
- No "future-proofing" or "just in case" code
- Features must address current, documented requirements

**Review Checks:**
- ❌ "Flexible" APIs for hypothetical use cases
- ❌ Unused parameters or configuration options
- ❌ Code for features not in current requirements

### 4. DRY - Don't Repeat Yourself

- Extract duplicated logic into shared functions/modules
- Consolidate similar patterns
- But: prefer clarity over forced abstraction

**Review Checks:**
- ❌ Copy-pasted code blocks (>5 lines)
- ❌ Duplicate logic across files
- ✅ Appropriate use of shared utilities

### 5. Single Responsibility Principle

- Each function/class does ONE thing well
- If describing what code does requires "and", split it
- Clear separation of concerns

**Review Checks:**
- ❌ Functions doing multiple unrelated things
- ❌ Classes with mixed responsibilities
- ❌ Modules without clear, focused purpose

**Philosophy Violations = Critical Issues**: Any code violating these principles must be flagged as 🔴 Critical.

---

## Review Focus Areas

### 1. **Code Quality & Readability** 📜

- **Simplicity & Clarity**: Code should be straightforward and self-explanatory. If extensive comments are needed, the code is too complex (KISS).
- **Single Responsibility**: Each function/class does ONE thing well. If description requires "and", split it (SRP).
- **Typing & Clear Contracts**: All functions, methods, and classes should have clear type definitions and annotations where the language supports it.
- **No Duplication**: Extract repeated logic (>5 lines) into shared utilities. Avoid copy-paste coding (DRY).
- **Data Validation**: Use appropriate libraries or built-in mechanisms for validating and sanitizing structured data (e.g., API inputs, configurations).
- **Structured Logging**: Employ a structured logging framework for application output. Avoid direct console outputs (like `print()` or `console.log()`) in application logic.
- **Robust Error Handling**: Implement specific and explicit error handling. Avoid catching overly broad exceptions, and provide meaningful error messages.
- **Style Guide Adherence**: Code must conform to the project's established style guide (e.g., PEP 8 for Python, Google Style Guide for Java/C++, etc.).
- **Code Documentation**: All public APIs (functions, classes, modules) must have clear, well-formatted documentation (e.g., docstrings, JSDoc) explaining their purpose, parameters, return values, and any exceptions they might raise.

### 2. **Modern Practices & Idioms** ✨

- **Use of Current Features**: Utilize modern, stable features of the language, libraries, and frameworks - but only when they solve current problems (YAGNI).
- **Idiomatic Code**: The code should be idiomatic for the language, promoting clarity, conciseness, and efficiency (KISS).
- **Avoid Deprecated Patterns**: Ensure no deprecated functions, classes, or patterns are introduced into the codebase.
- **No Over-Engineering**: Resist adding "flexible" or "extensible" solutions for hypothetical future needs (YAGNI, Ockham's Razor).

### 3. **Security** 🔒

- **Input Validation & Sanitization**: All external inputs (e.g., API requests, user-submitted data, file uploads) must be strictly validated and sanitized to prevent injection attacks.
- **Vulnerability Prevention**: Actively check for common vulnerabilities relevant to the technology stack (e.g., SQL Injection, Cross-Site Scripting (XSS), insecure deserialization).
- **Secret Management**: **No hardcoded secrets** (API keys, passwords, tokens). Use environment variables, a secrets manager, or an equivalent secure method.
- **Authentication & Authorization**: Ensure that new or modified endpoints and resources are properly protected with appropriate checks.

### 4. **Architecture & Structure** 🏛️

- **Modularity & Cohesion**: Features should be self-contained and modular. Code related to a single responsibility should be grouped together logically (SRP).
- **Separation of Concerns**: Maintain a clear separation between different application layers (e.g., presentation, business logic, data access) (SRP).
- **Minimal Abstractions**: Only introduce new abstractions when they solve a current, concrete problem (Ockham's Razor, YAGNI).
- **No Speculative Design**: Architecture should address current requirements, not hypothetical future needs (YAGNI).
- **Simplicity First**: Prefer simple, straightforward structures over complex patterns (KISS).
- **Test Organization**: Tests should be organized logically, either co-located with the source code or in a parallel directory structure.
- **Pattern Reuse**: Leverage existing architectural patterns and structures before creating new ones (DRY, Ockham's Razor).

### 5. **Static Analysis & Linting** 🤖

- **Clean Pass**: The code must pass all configured linter and static analysis checks without generating new errors or warnings. Fixes should be applied where possible.

### 6. **Testing** 🧪

- **Sufficient Coverage**: New features and logic must be accompanied by corresponding unit, integration, or end-to-end tests.
- **Edge Case Handling**: Tests must cover not only the "happy path" but also edge cases, invalid inputs, and failure scenarios.
- **Dependency Mocking**: External services and dependencies (e.g., databases, third-party APIs) should be properly mocked or stubbed in unit tests to ensure isolation and speed.

### 7. **Performance** 🚀

- **Algorithmic Efficiency**: Algorithms and data structures should be appropriate for the task to avoid performance bottlenecks.
- **Resource Optimization**: Be mindful of potential issues like N+1 database queries, memory leaks, or inefficient resource handling.
- **Concurrency/Asynchronicity**: If asynchronous patterns are used, ensure they are implemented correctly and do not introduce race conditions or deadlocks.

### 8. **Documentation** 📚

- **Project README**: The main `README.md` should be updated if these changes affect project setup, configuration, or execution.
- **Developer Documentation**: Any internal architectural documents, contribution guides, or wikis should be updated to reflect significant changes.

---

## Review Output

Create a concise review report using the following markdown template. Save the report to a relevant location (e.g., `PRPs/code_reviews/review_[#].md`), ensuring you increment the number based on existing files.

```markdown
# Code Review #[number]

## Summary

[2-3 sentence overview]

## Design Philosophy Compliance

**KISS (Simplicity)**: ✅ Pass / ❌ Fail
**Ockham's Razor (Necessity)**: ✅ Pass / ❌ Fail
**YAGNI (Current Requirements)**: ✅ Pass / ❌ Fail
**DRY (No Duplication)**: ✅ Pass / ❌ Fail
**SRP (Single Responsibility)**: ✅ Pass / ❌ Fail

## Issues Found

### 🔴 Critical (Must Fix)

**Design Philosophy Violations:**
- [KISS/Ockham/YAGNI/DRY/SRP violations with file:line and fix]

**Security/Functionality:**
- [Critical security or functional issues with file:line and fix]

### 🟡 Important (Should Fix)

- [Issue with file:line and suggested fix]

### 🟢 Minor (Consider)

- [Improvement suggestions]

## Good Practices

- [What was done well, including philosophy adherence]

## Test Coverage

Current: X% | Required: 80%
Missing tests: [list]

## Philosophy Assessment

[Brief explanation of how well the code adheres to KISS, Ockham's Razor, YAGNI, DRY, and SRP principles]

Save report to PRPs/code_reviews/quick-review[#].md (check existing files first)
```
