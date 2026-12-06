# Research Release Guidelines

These guidelines support consistent, auditable releases. Apply the items relevant to each project; do not create empty deliverables or imply evidence that is not available.

## Research status vocabulary

Use the narrowest status supported by evidence:

- **Research interest / Planned:** a proposed direction only; no completed result is implied.
- **Work in progress:** active work exists but is not yet a public research release.
- **Public research release:** versioned public materials are available (identify what is and is not included).
- **Submitted manuscript:** a manuscript has been submitted; this does not imply acceptance or peer review.
- **Peer-reviewed publication:** a publication record and its peer-review status can be verified.
- **Independently verified external use:** a named external party or reproducible evidence confirms actual use; do not infer this from downloads, views, docket posting, or self-report alone.

## Project release checklist

A mature project should include, as appropriate:

- README.md stating scope, status, intended use, evidence, and limitations;
- CITATION.cff for software citation, with validated author and identifier information;
- research question, methodology, data provenance, licensing, and privacy considerations;
- reproducibility instructions, environment/dependency specification, and source code;
- only synthetic or permitted public data—never restricted or confidential records;
- evaluation results with split design, metrics, run/version details, and output provenance;
- limitations, known failure modes, and non-claims;
- version history and a release tag for immutable versions;
- SHA256SUMS.txt for files in a versioned research package, verified before publication.

A checksum manifest documents integrity of the identified package at release time. Do not alter an already-published asset or silently regenerate a versioned package. Publish corrections as a new version and explain the change.

## Repository structure and citation

Keep a project in a stable, descriptive directory under research/. Avoid renaming or moving published project paths. Separate citation of code, a paper, a regulatory submission, and a dataset according to what a reader actually uses. Do not create a DOI unless an authorized DOI registration service has issued one.

## Current planned directions

The following are roadmap items, not public results:

1. Accounting-Aware Fund-Flow Graph / Graph-Based Financial Auditing
2. SEC AAER and XBRL Financial Misconduct Benchmark
3. Regulatory Enforcement Analytics

Only add public project files once there is authorized, documented material to release.
