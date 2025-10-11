# Translating QuantDSL

## 1. Overview & Purpose

In this project, your task is to translate the QuantDSL Python codebase to Rust. This
repository—which already resolves numpy/script issues to be compatible with Python 3.13—will
serve as the starting point for modernizing our financial analytics engine. Your solution should
not only migrate the code but also integrate mechanisms to leverage Python dependencies
within Rust where needed.
Your project will involve:
● **Error Diagnosis and Resolution:**
Run the tests with
python -m unittest discover quantdsl.tests -v
and identify the error(s) related to the DSL implementation. Use creative reasoning and
LLM‑assisted analysis to understand and resolve the issue.
● **Type Enhancement Using LLMs:**
Add inferred types for all functions, methods, and class/instance variables throughout
the repository. Document the type assumptions and any limitations in your developer
notes.
● **Python-to** ‑ **Rust Mapping Strategy:**
Research and evaluate existing tools (e.g., RustPython, PyO3, PytoMany) for
translating Python code to Rust. Propose and justify the best approach to achieve an
effective translation.
● **Module Import Analysis:**
Use Python’s inspect module to determine the import structure across the codebase.
Develop heuristics to map these imports to their Rust counterparts (using available Rust
crates or custom modules).
● **Scenario Execution and Debugging:**
Run the interest rate swap scenario on both the Python and Rust codebases. Capture
and compare stack traces and runtime outputs. Feed discrepancies to Qwen‑2.5‑coder


(or equivalent reasoning tools) to iteratively patch and improve the Rust translation.
This project will ultimately help us ensure that the translated code maintains its financial pricing
logic—particularly for applications like interest rate swaps—while taking full advantage of Rust’s
performance and safety guarantees.

## 2. Project Scenario

Imagine a world where financial experts no longer need to code every quantitative detail.
Instead of manually implementing low‑level numerical routines, a comprehensive DSL abstracts
the grunt work of quantitative modeling. This DSL is envisioned as a powerful library that
subsumes and extends the functionality of rateslib—which currently covers only a few specific
financial instruments and their pricing/risk management.
In this scenario, financial analysts at a multinational bank can focus exclusively on high‑level
creative modeling. They simply describe complex financial scenarios in a succinct,
human‑readable DSL. For example, to evaluate a six‑month interest rate swap (where the bank
pays a fixed rate and receives a floating rate), the analyst would specify the relevant financial
instruments, discount curves, risk factors, and FX conversion details directly in the DSL. The
underlying engine then automatically handles all the numerical computations, pricing logic, and
risk assessments.
By abstracting away the coding required for quantitative analysis, this DSL empowers users to
explore and evaluate a wide range of financial models—from simple swaps to complex
multi‑asset portfolios—without getting bogged down in implementation details.

## 3. Objectives

Your solution must accomplish the following:

### Error Diagnosis and Resolution

```
● Run the tests with
python -m unittest discover quantdsl.tests -v
and identify the error(s) related to the DSL implementation.
● Use creative reasoning and LLM‑assisted analysis to understand and resolve the issue.
```
### Type Enhancement Using LLMs


```
● Add inferred types for all functions, methods, and class/instance variables throughout the
repository.
● Document the type assumptions and any limitations in your developer notes.
```
### Python-to ‑ Rust Mapping Strategy

```
● Research and evaluate existing tools (e.g., RustPython, PyO3, PytoMany) for translating
Python code to Rust.
● Propose and justify the best approach to achieve an effective translation.
```
### Module Import Analysis

```
● Use Python’s inspect module to determine the import structure across the codebase.
● Develop heuristics to map these imports to their Rust counterparts (using available Rust
crates or custom modules).
```
### Scenario Execution and Debugging

```
● Run the interest rate swap scenario on both the Python and Rust codebases.
● Capture and compare stack traces and runtime outputs.
● Feed discrepancies to Qwen‑2.5‑coder (or equivalent reasoning tools) to iteratively patch
and improve the Rust translation.
```
## 4. Technical Requirements

```
● Language & Frameworks:
○ Primary implementation in Rust.
○ Maintain compatibility with Python modules where necessary (via integration
libraries like PyO3 or similar).
● Codebase Analysis & Documentation:
```

```
○ Annotate the Python codebase with LLM‑inferred types.
○ Document any heuristics used for mapping Python imports to Rust.
● Version Control:
○ Use Git, preferably with a public repository (e.g., GitHub) to track your progress
and iterations.
● Testing & Debugging:
○ Ensure that unit tests pass on the Python side before and after migration.
○ Develop tests to validate that the Rust translation produces equivalent outputs for
key scenarios.
● Deployment & Execution:
○ Provide clear instructions for setting up the environment and running both the
Python and Rust implementations.
○ (Optional) Include scripts or Docker configurations for simplified setup.
```
## 5. Deliverables

```
● Functional Codebase:
○ Translation Module:
A Rust project that mirrors the functionality of the original QuantDSL repository.
○ Error Fixes & Type Annotations:
Documented modifications that resolve the test errors and add comprehensive
type annotations.
● Technical Documentation:
○ Developer Guide:
A detailed description of your translation process, including:
■ The strategy for mapping Python constructs to Rust.
■ The role of off‑the‑shelf tools and any custom heuristics used.
```

```
■ Steps taken to debug and verify the interest rate swap scenario.
○ User Guide:
Instructions for running the tests, setting up the environment, and executing the
scenario.
● Test Cases:
○ Unit and integration tests that compare the behavior of the Python and Rust
implementations, particularly for the interest rate swap calculations.
```
## 6. Evaluation Criteria

Your project will be assessed based on:
● **Functionality & Accuracy:**
○ Does the Rust translation accurately replicate the Python DSL’s behavior?
○ Are the interest rate swap calculations consistent across both implementations?
● **Code Quality & Design:**
○ Is the code well‑structured, modular, and maintainable?
○ Have best practices for Rust and Python interoperability been observed?
● **Documentation & Type Annotation:**
○ Is the process clearly documented, including the reasoning behind translation
decisions?
○ Are LLM‑inferred type annotations comprehensive and informative?
● **Innovation & Problem Solving:**
○ Effectiveness in using creative debugging methods (e.g., LLM and
Qwen‑2.5‑coder assistance) to resolve errors.
○ Novelty in mapping strategies from Python to Rust.


## 7. Timeline and Submission Guidelines

```
● Duration:
2 ‑ 3 weeks from the project assignment date.
● Checkpoints:
Schedule interim reviews to present progress, clarify questions, and receive feedback.
● Submission:
Submit the complete source code, all documentation, test cases, and any relevant
artifacts through your Git repository link.
```
## 8. Additional Context and Resources

```
● QuantDSL Repository:
GitHub - ArnabKar/quantdsl
● Rust Interoperability Tools:
○ RustPython
○ PyO
○ PytoMany
● Financial Instrument and Interest Rate Swap Fundamentals:
Review guides on constructing discount curves, swap pricing, and FX conversions to
fully understand the financial context.
● Additional Useful Links:
○ Generate Graph of the Imports (StackOverflow)
○ Printing a Backtrace in Rust Without Panicking (StackOverflow)
○ Eventsourcing Examples
○ Bridging Worlds Part 1: Python to Rust (Medium)
● LLM and Automated Debugging:
Consider available LLMs and reasoning models for type inference and automated error
```

analysis, including Qwen‑2.5‑coder for processing stack traces.
