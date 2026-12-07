# Development Workflow

## 1. Purpose

This document defines the development workflow for
Trayectoria Matemática.

The workflow establishes a consistent process for managing
requirements, implementation, testing, review, and
completion of software development activities.

## 2. Project Management Tool

GitHub Projects is the central platform for managing
the development workflow.

The project contains four primary views:

- Product Backlog.
- Scrum Board.
- Sprint Planning.
- Testing & Quality Assurance.

## 3. Workflow Statuses

### 3.1 Backlog

Represents requirements that have been identified but
are not yet ready for implementation.

Activities include:

- Requirements analysis.
- Requirements refinement.
- Identification of dependencies.
- Prioritization.
- Acceptance criteria definition.
- Preliminary test scenario identification.

Exit condition:

The User Story satisfies the Definition of Ready.

### 3.2 Ready

Represents a User Story that is sufficiently understood,
refined, and prepared for implementation.

Requirements include:

- Clear functional requirements.
- Defined acceptance criteria.
- Identified dependencies.
- Relevant non-functional requirements.
- Estimated Story Points.
- Defined priority.
- Identified testing requirements.

Remaining dependencies must have a documented
implementation sequence and mitigation plan.

Exit condition:

The User Story is selected for active development
and no unresolved dependency prevents its implementation.

### 3.3 In Progress

Represents a User Story under active development.

Activities include:

- Technical design.
- Database design when applicable.
- Software implementation.
- Unit testing.
- Integration testing.
- Continuous code verification.
- Technical documentation.
- Requirements traceability.

Shift-Left Testing must be incorporated throughout
implementation.

Test execution should begin as early as applicable
implementation artifacts become available.

Exit condition:

Implementation is sufficiently complete for formal
verification.

### 3.4 Testing

Represents a User Story undergoing structured software
verification.

Testing activities may include:

- Unit testing.
- Integration testing.
- Functional testing.
- End-to-end testing.
- Regression testing.
- Security testing.
- Accessibility testing.
- Performance testing.
- Load testing.
- Stress testing.
- Mathematical correctness testing.

Only applicable test categories are required for
each User Story.

All identified defects must be documented.

Defects affecting acceptance criteria, required tests,
or mandatory quality requirements must be resolved
before completion.

Critical and high-severity defects must be resolved.

Non-blocking defects may be deferred when their impact
has been evaluated and their deferral has been
documented and explicitly approved.

Defect deferral must not invalidate acceptance criteria,
required test results, or mandatory quality requirements.

Exit condition:

All required tests have passed and the supporting
test evidence has been recorded.

### 3.5 Review

Represents a User Story undergoing final technical
and functional review.

Review activities include:

- Code review.
- Acceptance criteria verification.
- Requirements traceability verification.
- Documentation review.
- Security review when applicable.
- Mathematical correctness validation.
- Pedagogical validation when applicable.
- User Acceptance Testing when applicable.
- Verification of test evidence.
- Review of unresolved and deferred defects.
- Verification of integration readiness.

Self-review must not be represented as independent
code review or independent verification.

Exit condition:

The User Story satisfies all applicable Definition
of Done criteria, including integration into the
designated branch.

### 3.6 Done

Represents a completed User Story that satisfies
the Definition of Done.

Completion requires:

- Implementation completed.
- Acceptance criteria satisfied.
- Required tests passed.
- Required reviews completed.
- Documentation updated.
- Requirements traceability maintained.
- No unresolved critical or high-severity defects.
- No unresolved defects affecting acceptance criteria
  or mandatory quality requirements.
- Deferred non-blocking defects documented and approved.
- Required test evidence recorded.
- Test evidence remains valid for the integrated
  implementation.
- Test Status set to Passed.
- Changes integrated into the designated branch.

Completion does not necessarily indicate that the
feature has been deployed to production.

## 4. Workflow Transitions

The standard workflow is:

Backlog -> Ready -> In Progress -> Testing -> Review -> Done

The workflow is iterative rather than strictly sequential.

A User Story may return to an earlier status when
additional work is required.

Examples:

- Ready to Backlog: Requirements need further refinement.
- Testing to In Progress: A defect requires correction.
- Review to In Progress: Implementation changes are needed.
- Review to Testing: Additional verification is required.
- Done to Backlog: An approved reopening requires further
  development.

Status transitions must reflect the actual state of
the work.

When a User Story returns to an earlier status,
previous test results must be evaluated to determine
whether they remain valid.

Historical testing and development evidence must
be preserved.

## 5. Testing Status

Testing Status is managed independently from the
development workflow status.

The GitHub Project field is named Test Status.

### 5.1 Not Started

Required test execution has not yet begun.

Preliminary test planning and test design may
already have been completed.

### 5.2 In Progress

Required testing activities are being performed.

Verification has not yet been completed.

### 5.3 Passed

All currently required tests have passed and the
corresponding evidence has been recorded.

Required validation evidence must also be available
when applicable.

Test evidence must identify the tested software
version or Git commit.

A Passed Test Status does not independently indicate
that all Definition of Done criteria have been satisfied.

### 5.4 Failed

One or more required tests have failed.

Related defects must be documented and resolved.

Corrected defects must be retested.

Relevant regression testing must be performed
when applicable.

### 5.5 Blocked

Required testing cannot continue because of an
unresolved dependency, environment problem,
or other impediment.

The reason for the blocked status must be documented.

A previously passed Test Status must be reconsidered
when relevant implementation or requirements change.

Missing, blocked, or invalidated test evidence
must not be interpreted as successful verification.

## 6. Defect Management

Defects identified during development or testing
must be documented.

Each defect should include:

- Defect identifier.
- Related User Story.
- Related requirement when applicable.
- Related acceptance criterion when applicable.
- Related test case when applicable.
- Description.
- Steps to reproduce.
- Expected result.
- Actual result.
- Severity.
- Supporting evidence.
- Resolution status.
- Corrective implementation when applicable.
- Retest result when applicable.

Defects may be managed using GitHub Issues with
the Item Type field set to Bug.

### 6.1 Blocking Defects

Blocking defects prevent a User Story from
satisfying its Definition of Done.

These include:

- Critical defects.
- High-severity defects.
- Defects affecting acceptance criteria.
- Defects causing required tests to fail.
- Defects affecting mandatory quality requirements.

Blocking defects must be resolved before the
affected User Story can be marked Done.

### 6.2 Non-Blocking Defects

Non-blocking defects may be deferred when their
impact does not prevent the User Story from
satisfying its Definition of Done.

Deferred defects must include:

- Documented description.
- Impact assessment.
- Reason for deferral.
- Explicit approval.
- Reference to the corresponding GitHub Issue.

Deferred defects must remain visible for future
prioritization and resolution.

### 6.3 Defect Verification

Corrected defects must be retested.

Relevant regression tests must be performed
when applicable.

Defect resolution must be supported by
verification evidence.

## 7. Requirements Traceability

Every User Story must maintain its unique Requirement ID.

Development activities should be traceable to:

- Parent Epic.
- Functional requirements.
- Non-functional requirements when applicable.
- Acceptance criteria.
- GitHub Issues.
- Source code changes.
- Git commits.
- Pull requests.
- Test cases.
- Test execution results.
- Related defects.
- Software releases when applicable.

Test execution evidence must identify the
software version or Git commit being verified.

Requirements changes must be evaluated to identify
their impact on implementation and testing artifacts.

Requirements traceability must remain consistent
with the Requirements Traceability document.

## 8. Workflow Management Rules

- Status changes must reflect actual progress.
- Test planning and test design must begin during
  requirements analysis.
- Test execution must begin as early as applicable
  implementation artifacts become available.
- A User Story must satisfy the Definition of Ready
  before entering active development.
- A User Story must not enter active implementation
  while an unresolved dependency prevents development.
- A User Story must not be marked Done solely because
  its implementation is complete.
- All applicable Definition of Done criteria must
  be satisfied before completion.
- Test results must be supported by evidence.
- Test evidence must identify the tested software
  version or Git commit.
- Blocked work must include an explanation.
- Requirements changes must be documented.
- Historical development and testing evidence must
  be preserved.
- Mathematical correctness must be verified
  when applicable.
- Pedagogical validity must be evaluated
  when applicable.
- Sensitive student information must be protected.
- Completion must remain distinguishable from
  production deployment.

## 9. Continuous Improvement

The workflow will be evaluated during Sprint
Retrospectives.

Improvements may be introduced based on:

- Development bottlenecks.
- Defect patterns.
- Testing results.
- Requirements changes.
- Team capacity.
- User feedback.
- Mathematical errors.
- Pedagogical inconsistencies.
- Requirements traceability difficulties.
- Technical and pedagogical lessons learned.