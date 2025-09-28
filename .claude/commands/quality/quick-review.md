# Quick Code Review

The primary goal of this code review is to ensure that all uncommitted changes meet established quality, security, and maintainability standards before they are committed. The review should be thorough but focused, providing clear, actionable feedback.

## Previous review report

Previous review report: $ARGUMENTS

May or may not be added, ignore the previous review if not specified.

## Review Process

1. **Identify Changes**: List all staged and unstaged files. This includes new, modified, and deleted files to understand the full scope of the changes.
2. **Analyze Diffs**: For each modified file, carefully examine the `diff` to pinpoint the specific additions, deletions, and alterations.
3. **Evaluate**: Assess the changes against the "Review Focus Areas" detailed below.
4. **Generate Report**: Synthesize your findings into the "Review Output" format.

---

## Review Focus Areas

### 1. **Code Quality & Readability** 📜

- **Typing & Clear Contracts**: All functions, methods, and classes should have clear type definitions and annotations where the language supports it.
- **Data Validation**: Use appropriate libraries or built-in mechanisms for validating and sanitizing structured data (e.g., API inputs, configurations).
- **Structured Logging**: Employ a structured logging framework for application output. Avoid direct console outputs (like `print()` or `console.log()`) in application logic.
- **Robust Error Handling**: Implement specific and explicit error handling. Avoid catching overly broad exceptions, and provide meaningful error messages.
- **Style Guide Adherence**: Code must conform to the project's established style guide (e.g., PEP 8 for Python, Google Style Guide for Java/C++, etc.).
- **Code Documentation**: All public APIs (functions, classes, modules) must have clear, well-formatted documentation (e.g., docstrings, JSDoc) explaining their purpose, parameters, return values, and any exceptions they might raise.

### 2. **Modern Practices & Idioms** ✨

- **Use of Current Features**: Utilize modern, stable features of the language, libraries, and frameworks.
- **Idiomatic Code**: The code should be idiomatic for the language, promoting clarity, conciseness, and efficiency.
- **Avoid Deprecated Patterns**: Ensure no deprecated functions, classes, or patterns are introduced into the codebase.

### 3. **Security** 🔒

- **Input Validation & Sanitization**: All external inputs (e.g., API requests, user-submitted data, file uploads) must be strictly validated and sanitized to prevent injection attacks.
- **Vulnerability Prevention**: Actively check for common vulnerabilities relevant to the technology stack (e.g., SQL Injection, Cross-Site Scripting (XSS), insecure deserialization).
- **Secret Management**: **No hardcoded secrets** (API keys, passwords, tokens). Use environment variables, a secrets manager, or an equivalent secure method.
- **Authentication & Authorization**: Ensure that new or modified endpoints and resources are properly protected with appropriate checks.

### 4. **Architecture & Structure** 🏛️

- **Modularity & Cohesion**: Features should be self-contained and modular. Code related to a single responsibility should be grouped together logically.
- **Separation of Concerns**: Maintain a clear separation between different application layers (e.g., presentation, business logic, data access).
- **Test Organization**: Tests should be organized logically, either co-located with the source code or in a parallel directory structure.
- **Extensibility**: The structure should accommodate future requirements without necessitating major refactoring.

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
Save report to PRPs/code_reviews/quick-review[#].md (check existing files first)
```
