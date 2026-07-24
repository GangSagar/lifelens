# AI Implementation and Documentation Alignment Rules

This document outlines the mandatory verification and alignment workflow that the AI assistant must follow before making any code modifications or implementing new features.

---

## 1. Pre-Implementation Review
Before writing any code, modifying files, or executing build commands:
* **Examine Documentation**: Locate, read, and understand all existing documentation, design documents, specifications, and architecture logs in the workspace.
* **Inspect Codebase with Graphify**: Analyze the codebase structure and relationships by querying or examining existing `graphify-out/` outputs and utilizing codebase graph features to ensure a complete understanding of the system's architecture.

## 2. Standards Verification and Fault Detection
Evaluate if the proposed implementation and the existing code/documentation align:
* **Check Standards**: Ensure the proposed solution matches the project's coding standards, patterns, and architectural rules.
* **Identify Faults**: Actively identify any errors, inconsistencies, or outdated information in the current documentation or codebase.
* **Use Relative Paths**: Always use relative paths (relative to the repository root or current file directory) instead of absolute local system paths when referencing files in documentation, configs, implementation plans, and checklists.


## 3. Developer Confirmation and Alignment
If any deviation from project standards is identified, or if there is any fault/inconsistency in the existing documentation:
* **Halt Implementation**: Do not make changes to source code or write new files.
* **Ask the Developer**: Prompt the developer with a clear summary of the conflict or fault, and ask for confirmation/approval to proceed.
* **Proceed based on Developer Feedback**:
  * **Approved**: Proceed to the next step of the implementation.
  * **Not Approved / Modified**: Adjust the approach and execute exactly what the developer instructs.

## 4. Post-Implementation Graphify Update
After completing any code implementation or documentation modifications:
* **Update Graphify**: Run the `graphify` build process (or update commands) to regenerate the architecture mapping and keep files under `graphify-out/` synchronized with the latest codebase state.

