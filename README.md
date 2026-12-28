# OpenHTA Workbench

An independent, local-first project for evidence synthesis, health economic modelling, and health technology assessment (HTA) scenario analysis. The goal is to let an analyst trace a cost-effectiveness result back to its source evidence and assumptions, then reproduce it.

## Project status

Early development. There is no runnable release yet. The first release is planned as a local demo that requires no account or paid API key.

## First release

Using a fictional treatment, one comparator, and synthetic evidence, the demo will let you:

1. Import and screen citations against defined eligibility criteria.
2. Review and approve model inputs with a source location, units, and a decision record.
3. Run a three-state cohort model and report incremental cost, quality-adjusted life years (QALYs), and cost-effectiveness.
4. Change price or duration of treatment benefit and compare the results with the base case. Where supported by the model, calculate a price consistent with a user-selected cost-effectiveness threshold.
5. Export the scenario, input versions, evidence references, and assumptions so another analyst can reproduce it.

## Planned modules

- **Evidence Studio:** Screening, source-linked extraction, and reviewer approval.
- **Economic Model:** Deterministic calculations and sensitivity analysis, with tests separate from the interface.
- **Access Simulator:** A NICE-inspired submission stress test for evidence and price scenarios. It will show what assumptions drive the results, not predict how a committee will vote.

Later candidates include optional AI-assisted review, network meta-analysis, survival extrapolation, and budget impact modelling. Committee forecasting is outside the first release and would require separate validation.

## Contributing and data

Open an issue for a method proposal, bug report, or synthetic test case. For model changes, describe the assumption, expected result, and a reproducible test. Do not upload patient-level data, confidential submissions, credentials, or materials you lack permission to share.

## Intended use

For research, education, and workflow prototyping. Outputs are not validated for regulatory submissions or reimbursement decisions. This is an independent project and is not affiliated with or endorsed by LOON, NICE, or any HTA body.

## Licence

Project software and documentation are available under the [MIT License](LICENSE). Third-party materials, if added, remain subject to their own terms.
