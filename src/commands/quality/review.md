# Code Review

Please perform a comprehensive code review of the current changes or specified files.

**Design Philosophy First**: All code must adhere to KISS, Ockham's Razor, YAGNI, DRY, and SRP principles. Violations of these fundamental principles are treated as **Critical issues** that must be fixed before merge.

## Review Scope

$ARGUMENTS

## Core Design Philosophy

**All code changes must adhere to these fundamental principles. Violations are flagged as Critical issues.**

### 1. KISS - Keep It Simple, Stupid

- Solutions should be straightforward and easy to understand
- Avoid clever tricks that sacrifice clarity
- If code needs extensive comments to explain, it's too complex

**Review Checks:**

- ❌ Overly complex logic (>3 nested levels)
- ❌ Clever one-liners that obscure intent
- ❌ Unnecessary abstractions or patterns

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

## Review Process

1. **Understand the Changes**
   - **Staged Changes**: Review the changes queued for the next commit (e.g., `git diff --staged`).
   - **Specific Files/Folders**: Read and analyze the specified source files.
   - **Pull/Merge Request**: Examine the full context of the PR/MR, including its description, comments, and the diff.
   - **Branch Comparison**: Compare the feature branch against the main integration branch (e.g., `git diff origin/main`).

## Review Focus Areas

### 1. Correctness & Reliability ✅

- **Error Handling**: The code gracefully handles potential errors, exceptions, and invalid states without crashing.
- **Data Validation**: All incoming data (from users, APIs, databases) is validated and sanitized. Data models are well-defined.
- **Type Safety**: Functions, classes, and variables use appropriate types where the language supports it (e.g., static types, generics, interfaces).
- **Logic**: The code correctly implements the intended business logic and handles all edge cases.

### 2. Maintainability & Readability 📖

- **Simplicity & Clarity**: Code should be straightforward and self-explanatory. If extensive comments are needed, the code is too complex (KISS).
- **Single Responsibility**: Each function/class does ONE thing well. If description requires "and", split it (SRP).
- **No Duplication**: Extract repeated logic (>5 lines) into shared utilities. Avoid copy-paste coding (DRY).
- **Style Guide**: The code adheres to the established style guide for the language and project (e.g., GoFmt, Prettier, Checkstyle).
- **Documentation**: Public APIs, complex logic, and important architectural decisions are documented with clear comments (e.g., JSDoc, JavaDoc, GoDoc).
- **Logging**: Uses a structured logger for important events and errors instead of printing directly to the console.
- **Idiomatic Code**: Follows the common conventions and patterns of the programming language and its ecosystem (KISS).

### 3. Architecture & Design 🏛️

- **Modularity**: Features are self-contained and loosely coupled. Code related to single responsibility grouped logically (SRP, Separation of Concerns).
- **Minimal Abstractions**: Only introduce new abstractions when they solve a current, concrete problem (Ockham's Razor, YAGNI).
- **No Speculative Design**: Architecture should address current requirements, not hypothetical future needs (YAGNI).
- **Simplicity First**: Prefer simple, straightforward structures over complex patterns (KISS).
- **Reusability (DRY)**: Shared logic is placed in common modules to avoid code duplication ("Don't Repeat Yourself").
- **Pattern Reuse**: Leverage existing architectural patterns and structures before creating new ones (DRY, Ockham's Razor).
- **Dependency Management**: Dependencies are clearly defined, justified, and kept up-to-date. No unnecessary dependencies (Ockham's Razor).

### 4. Security 🛡️

- **Input Sanitization**: All user-provided input is treated as untrusted and properly sanitized to prevent injection attacks (e.g., SQLi, XSS, Command Injection).
- **Secrets Management**: No hardcoded secrets (API keys, passwords, credentials). Uses a secure method for storing and accessing secrets.
- **Authentication & Authorization**: Securely implements access control to protect sensitive data and operations.
- **Dependencies**: Uses dependencies that are actively maintained and free from known critical vulnerabilities.

### 5. Performance 🚀

- **Efficiency**: The code uses efficient algorithms and data structures. It avoids common performance pitfalls like N+1 queries or unnecessary loops.
- **Simple Solutions First**: Prefer straightforward implementations; optimize only when there's a proven performance problem (KISS, YAGNI).
- **Resource Management**: Properly manages resources like memory, file handles, and network connections.
- **Concurrency**: Uses asynchronous operations, threading, or parallelism correctly and safely where appropriate - but only when actually needed (YAGNI).

### 6. Testing 🧪

- **Coverage**: New logic is accompanied by meaningful unit, integration, or end-to-end tests. Critical paths and edge cases are covered.
- **Isolation**: Unit tests are isolated from external systems (e.g., databases, APIs) through the use of mocks, stubs, or fakes.
- **Organization**: Tests are organized logically, either co-located with the source code or in a dedicated test directory.

### 7. Project Tooling & Documentation 🛠️

- **Static Analysis**: Code passes checks from linters and static analysis tools.
- **README**: The `README.md` is clear, concise, and provides up-to-date setup and usage instructions.
- **Developer Docs**: Any internal architectural or contribution guides are updated as needed.

## Review Output

Create a concise review report using the following template. Save the report to `docs/code_reviews/review_[number].md` (or a similar project-defined path), incrementing the number for each new review.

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

Save report to PRPs/code_reviews/review[#].md (check existing files first)
```
