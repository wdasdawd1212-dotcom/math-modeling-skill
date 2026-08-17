# Report and portfolio packaging

## Competition report

Use this order unless the competition requires another format:

1. Executive summary: problem, approach, key numerical findings, and limitations.
2. Problem restatement and deliverable map.
3. Assumptions with justification and failure implications.
4. Symbols, units, and data provenance.
5. Data cleaning and exploratory findings.
6. Baseline and candidate rationale.
7. Model derivation and algorithm.
8. Validation, sensitivity, uncertainty, and failure cases.
9. Results tied to each subproblem.
10. Strengths, limitations, and actionable recommendations.

Every figure must have readable axes, units, legend where needed, and a caption that states the result. Every table must declare metric direction and evaluation split.

## Recruiter-facing portfolio

Make the repository understandable in three minutes:

- Open with the real decision and one defensible result, not a list of libraries.
- Add a small architecture/data-flow diagram.
- Provide environment setup and one command that reproduces a representative run.
- Include a tiny public or synthetic sample if the original data cannot be shared.
- Show the baseline-to-final-model improvement and the validation design.
- Link code modules to report sections and generated artifacts.
- Include tests for one formula, one edge case, and one end-to-end smoke path.
- State what AI generated, what the author verified, and where human judgment entered.
- Avoid unsupported claims such as “production ready,” “state of the art,” or a contest award not received.

## Strong project story for AI-coding roles

Frame the case as an agentic system rather than a one-off notebook:

`unstructured prompt → structured specification → data audit → candidate plan → executable experiment → evidence checks → report artifacts`

Highlight schema design, deterministic tools, guardrails against leakage and fabricated results, tool-use traces, tests, failure recovery, and evaluation. These are stronger AI-coding signals than merely calling an LLM API.
