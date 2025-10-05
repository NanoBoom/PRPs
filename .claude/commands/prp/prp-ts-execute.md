# Execute TypeScript PRP

## PRP File: $ARGUMENTS

## Mission: One-Pass TypeScript Implementation Success

PRPs enable working TypeScript/React code on the first attempt through:

- **Context Completeness**: Everything needed, nothing guessed
- **Progressive Validation**: 4-level gates catch errors early
- **Pattern Consistency**: Follow existing TypeScript/React codebase approaches
- **Type Safety**: Leverage TypeScript's compile-time error detection
- Read PRPs/README.md to understand PRP concepts

**Your Goal**: Transform the PRP into working TypeScript code that passes all validation gates and maintains type safety.

## Core Implementation Principles

**These principles guide every TypeScript/React implementation decision. When in doubt, choose simpler.**

### 1. KISS - Keep It Simple, Stupid

- Write straightforward TypeScript code, avoid type gymnastics
- Simple component logic beats clever abstractions
- If types become complex, question the component design

### 2. Ockham's Razor - Entities should not be multiplied without necessity

- Don't create new components/types beyond PRP requirements
- Reuse existing interfaces, hooks, and utilities from codebase
- Every new file/component must be explicitly in the PRP

### 3. YAGNI - You Aren't Gonna Need It

- **Only implement what the PRP explicitly requires**
- No "flexible" props or generic handlers for hypothetical cases
- No custom hooks unless PRP specifies them

### 4. DRY - Don't Repeat Yourself

- Use existing utilities and shared components
- Extract common types to shared locations
- But: prefer clear code over forced abstraction

### 5. Single Responsibility Principle

- Each component does ONE thing well
- Separate data fetching from UI rendering
- Keep hooks focused on single concerns

**TypeScript/React Implementation Reality Checks:**

```
❌ "Let me add extra props for flexibility" → Only props in PRP
❌ "I'll create a custom hook for this" → Use existing patterns first
❌ "This needs a more sophisticated type" → Follow PRP type definitions
✅ "Does the PRP explicitly require this?" → This is the filter
```

## Execution Process

1. **Load PRP**
   - Read the specified TypeScript PRP file completely
   - Absorb all context, patterns, requirements and gather codebase intelligence
   - Use the provided documentation references and file patterns, consume the right documentation before the appropriate todo/task
   - Trust the PRP's context and guidance - it's designed for one-pass success
   - If needed do additional codebase exploration and research as needed
   - Pay special attention to TypeScript interfaces, component patterns, and Next.js App Router structure

2. **ULTRATHINK & Plan**
   - Create comprehensive implementation plan following the PRP's task order
   - Break down into clear todos using TodoWrite tool
   - Use subagents for parallel work when beneficial (always create prp inspired prompts for subagents when used)
   - Follow the TypeScript/React patterns referenced in the PRP
   - Use specific file paths, interface names, component names, and type definitions from PRP context
   - Never guess - always verify the codebase patterns and examples referenced in the PRP yourself
   - Consider TypeScript compilation dependencies (types before components, components before pages)

3. **Execute Implementation**
   - Follow the PRP's Implementation Tasks sequence, add more detail as needed, especially when using subagents
   - Use the TypeScript/React patterns and examples referenced in the PRP
   - Create files in locations specified by the desired codebase tree
   - Apply TypeScript naming conventions from the task specifications and CLAUDE.md
   - Ensure proper TypeScript typing throughout (interfaces, props, return types)
   - Follow Next.js App Router patterns for file-based routing

4. **Progressive Validation**

   **Execute the 4-level validation system from the TypeScript PRP:**
   - **Level 1**: Run TypeScript syntax & style validation commands from PRP (ESLint, tsc, Prettier)
   - **Level 2**: Execute component and hook unit test validation from PRP
   - **Level 3**: Run Next.js integration testing commands from PRP (dev server, API routes, production build)
   - **Level 4**: Execute TypeScript/React-specific validation from PRP (E2E, performance, accessibility)

   **Each level must pass before proceeding to the next.**

5. **Completion Verification**

   **Design Principle Compliance:**
   - [ ] ✅ KISS: TypeScript code is straightforward, no type gymnastics
   - [ ] ✅ Ockham's Razor: No components/types beyond PRP requirements
   - [ ] ✅ YAGNI: Only implemented what PRP requires, no extra features
   - [ ] ✅ DRY: Used existing utilities/components/types from codebase
   - [ ] ✅ SRP: Each component has single, clear responsibility

   **PRP Validation:**
   - Work through the Final Validation Checklist in the PRP
   - Verify all Success Criteria from the "What" section are met
   - Confirm all Anti-Patterns were avoided (especially TypeScript/React-specific ones)
   - Verify TypeScript compilation is successful with no errors
   - Ensure proper Server/Client component separation if using Next.js
   - Implementation is ready and working with full type safety

**Failure Protocol**: When validation fails, use the TypeScript/React patterns and gotchas from the PRP to fix issues, then re-run validation until passing. Pay special attention to:
- TypeScript compilation errors and type mismatches
- React hydration issues between server and client
- Next.js App Router specific requirements
- Component prop interface violations

**Over-Engineering Red Flags (Fix if found):**
- 🚫 Components with props not in PRP specifications
- 🚫 Custom hooks not specified in PRP
- 🚫 Complex TypeScript generics beyond PRP requirements
- 🚫 New abstractions when existing patterns work
- 🚫 "Flexible" component APIs for hypothetical use cases
- 🚫 Type definitions more complex than necessary

**Remember: Implement exactly what the PRP requires using existing TypeScript/React patterns, nothing more.**