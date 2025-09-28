# Code Review

Please perform a comprehensive code review of the current changes or specified files.

## Review Scope

$ARGUMENTS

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

- **Clarity**: The code is simple, clear, and easy to understand. It avoids overly clever or complex solutions.
- **Style Guide**: The code adheres to the established style guide for the language and project (e.g., GoFmt, Prettier, Checkstyle).
- **Documentation**: Public APIs, complex logic, and important architectural decisions are documented with clear comments (e.g., JSDoc, JavaDoc, GoDoc).
- **Logging**: Uses a structured logger for important events and errors instead of printing directly to the console.
- **Idiomatic Code**: Follows the common conventions and patterns of the programming language and its ecosystem.

### 3. Architecture & Design 🏛️

- **Modularity**: Features are self-contained and loosely coupled (Separation of Concerns).
- **Reusability (DRY)**: Shared logic is placed in common modules to avoid code duplication ("Don't Repeat Yourself").
- **Extensibility**: The design allows for new features to be added with minimal changes to existing code.
- **Dependency Management**: Dependencies are clearly defined, justified, and kept up-to-date.

### 4. Security 🛡️

- **Input Sanitization**: All user-provided input is treated as untrusted and properly sanitized to prevent injection attacks (e.g., SQLi, XSS, Command Injection).
- **Secrets Management**: No hardcoded secrets (API keys, passwords, credentials). Uses a secure method for storing and accessing secrets.
- **Authentication & Authorization**: Securely implements access control to protect sensitive data and operations.
- **Dependencies**: Uses dependencies that are actively maintained and free from known critical vulnerabilities.

### 5. Performance 🚀

- **Efficiency**: The code uses efficient algorithms and data structures. It avoids common performance pitfalls like N+1 queries or unnecessary loops.
- **Resource Management**: Properly manages resources like memory, file handles, and network connections.
- **Concurrency**: Uses asynchronous operations, threading, or parallelism correctly and safely where appropriate.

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

## Issues Found

### 🔴 Critical (Must Fix)

- [Issue with file:line and suggested fix]

### 🟡 Important (Should Fix)

- [Issue with file:line and suggested fix]

### 🟢 Minor (Consider)

- [Improvement suggestions]

## Good Practices

- [What was done well]

## Test Coverage

Current: X% | Required: 80%
Missing tests: [list]
Save report to PRPs/code_reviews/review[#].md (check existing files first)
```
