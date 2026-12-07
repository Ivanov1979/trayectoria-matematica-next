# Requirements Traceability

## 1. Purpose

This document establishes the requirements traceability
strategy for Trayectoria Matemática.

Its purpose is to maintain explicit relationships
between educational needs, software requirements,
technical design, implementation, testing, defects,
and software releases.

Requirements traceability supports:

- Requirements Engineering.
- Software Verification.
- Software Validation.
- Shift-Left Testing.
- Configuration Management.
- Software Quality Assurance.
- Change Impact Analysis.
- Continuous Improvement.

## 2. Scope

Requirements traceability applies throughout the
Software Development Life Cycle.

Traceability must be maintained for applicable:

- Epics.
- User Stories.
- Functional requirements.
- Non-functional requirements.
- Acceptance criteria.
- Architectural decisions.
- Technical design components.
- Database entities.
- Implementation components.
- Test cases.
- Test results.
- Software defects.
- Git commits.
- Pull requests.
- Software releases.

## 3. Traceability Objectives

The requirements traceability strategy aims to ensure:

- Every implemented requirement has a defined purpose.
- Every User Story belongs to an appropriate Epic.
- Every applicable requirement is verifiable.
- Every acceptance criterion has verification evidence.
- Every relevant test case has a defined purpose.
- Every defect is traceable to affected functionality.
- Requirements changes can be evaluated systematically.
- Completed functionality can be associated with
  a specific software version.

Traceability must be maintained throughout development
rather than reconstructed only at the end.

## 4. Requirements Baseline

The initial Product Backlog contains:

- 16 Epics.
- 126 User Stories.
- 142 uniquely identified backlog items.

The requirements baseline is maintained through:

- Version-controlled Markdown documentation.
- GitHub Issues.
- GitHub Projects.
- Parent-child issue relationships.

The initial baseline represents the documented
project scope at the time of its establishment.

The baseline may evolve through controlled
requirements refinement and change management.

Changes must remain traceable.

## 5. Requirements Hierarchy

The project uses the following requirements hierarchy:

Product Goal
    Epic
        User Story
            Functional Requirements
            Non-Functional Requirements
            Acceptance Criteria
                Test Cases
                    Test Results

The hierarchy supports progressive decomposition
from strategic objectives to verifiable requirements.

Relationships between requirements, design components,
and test cases may be many-to-many.

The hierarchy must not be interpreted as requiring
every requirement to have exactly one test case.

## 6. Unique Requirement Identification

Every Epic and User Story must have a stable
and unique Requirement ID.

Requirement IDs must remain consistent across:

- Requirements documentation.
- GitHub Issues.
- GitHub Projects.
- Technical documentation.
- Test documentation.
- Pull requests.
- Release documentation.

Requirement IDs must not be reused for unrelated
requirements.

GitHub Issue numbers and Requirement IDs represent
different identifiers.

Both should be preserved when applicable.

## 7. Epic Identification

Epics use the following naming convention:

EP-XX

Examples:

- EP-01: System Architecture.
- EP-02: Authentication and Authorization.
- EP-03: Curricular Architecture.
- EP-07: Interactive Mathematical Resources.
- EP-15: Software Quality and Testing.

An Epic represents a major functional or technical
area of the platform.

Each Epic may contain multiple User Stories.

## 8. User Story Identification

User Stories use the following naming convention:

US-XX.XX

The first number identifies the parent Epic.

The second number identifies the User Story
within that Epic.

Examples:

- US-01.01: Next.js Configuration.
- US-01.02: PostgreSQL Database.
- US-01.03: Prisma ORM.
- US-02.01: Teacher Registration.
- US-07.04: Interactive Mathematical Bar Models.

User Story identifiers must remain stable even
when backlog ordering changes.

## 9. Functional Requirement Identification

Functional requirements should be uniquely identifiable
within their corresponding User Story.

The proposed fully qualified naming convention is:

FR-US-XX.XX-NNN

Example:

FR-US-02.01-001

This identifier represents the first functional
requirement associated with US-02.01.

Existing local functional requirement identifiers
must be preserved.

A fully qualified identifier may be constructed
using the parent User Story ID and the existing
local requirement identifier.

Existing requirements must not be renumbered
without a controlled migration and mapping.

## 10. Non-Functional Requirement Identification

Non-functional requirements should be uniquely
identifiable.

The proposed naming convention for story-specific
non-functional requirements is:

NFR-US-XX.XX-NNN

Example:

NFR-US-02.01-001

Cross-cutting non-functional requirements may use
the following naming convention:

NFR-XXX-NNN

Examples:

- NFR-SEC-001: Security.
- NFR-PERF-001: Performance.
- NFR-ACC-001: Accessibility.
- NFR-REL-001: Reliability.
- NFR-PRIV-001: Data Privacy.

Cross-cutting requirements may apply to multiple
User Stories.

Their applicability must be documented.

## 11. Acceptance Criteria Identification

Acceptance criteria should be uniquely identifiable
within their corresponding User Story.

The proposed fully qualified naming convention is:

AC-US-XX.XX-NNN

Example:

AC-US-02.01-001

Acceptance criteria must describe observable and
verifiable conditions.

Each acceptance criterion should be traceable to
one or more functional or non-functional requirements.

Existing acceptance criteria must be preserved
when introducing fully qualified identifiers.

## 12. Test Case Identification

Test cases must have stable identifiers.

The proposed naming convention is:

TC-US-XX.XX-NNN

Example:

TC-US-02.01-001

Each test case should include:

- Test Case ID.
- Related Requirement ID.
- Related functional requirements.
- Related non-functional requirements when applicable.
- Related acceptance criteria.
- Test category.
- Test objective.
- Preconditions.
- Test data.
- Test procedure.
- Expected result.

Test execution results must be recorded separately
from the reusable test case definition.

## 13. Test Categories

Test cases may belong to one or more categories:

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
- Pedagogical validation.
- User Acceptance Testing.

The applicable categories must be determined
according to the requirement and its risks.

Not every User Story requires every test category.

## 14. Test Execution Evidence

Each test execution should record:

- Test execution identifier.
- Test Case ID.
- Execution date.
- Tested software version or Git commit.
- Testing environment.
- Relevant test data.
- Expected result.
- Actual result.
- Execution status.
- Supporting evidence.
- Related defects when applicable.

Test execution statuses may include:

- Not Run.
- Passed.
- Failed.
- Blocked.

Multiple executions of the same test case must
remain distinguishable.

Previous successful results must not automatically
be considered valid after relevant implementation
or requirements changes.

## 15. User Story Test Status

GitHub Projects uses the following Test Status
values at the User Story level:

- Not Started.
- In Progress.
- Passed.
- Failed.
- Blocked.

These values summarize the overall verification
state of a User Story.

A User Story may be assigned Passed only when
all applicable required tests have passed and
required validation evidence is available.

A User Story must not be assigned Passed solely
because one test case has passed.

When required tests fail, the User Story must
not be considered successfully verified.

When relevant changes invalidate previous test
results, the Test Status must be reconsidered.

Test Status does not replace individual test
execution records.

## 16. Forward Traceability

Forward traceability establishes relationships
from requirements toward their implementation
and verification.

A requirement should be traceable to applicable:

- Acceptance criteria.
- Architectural decisions.
- Technical design components.
- Database entities.
- API endpoints.
- User interface components.
- Mathematical resources.
- Implementation components.
- Test cases.
- Test execution results.
- Software releases.

Forward traceability helps identify requirements
that have not been implemented or verified.

## 17. Backward Traceability

Backward traceability establishes relationships
from implementation and testing artifacts back
to their originating requirements.

A software component should be traceable to
the requirements or approved technical decisions
that justify its existence.

A test case should be traceable to the requirement,
risk, defect, or quality condition it verifies.

Backward traceability helps identify:

- Unnecessary functionality.
- Unapproved scope expansion.
- Tests without a defined purpose.
- Implementation changes without justification.
- Missing requirements documentation.

## 18. Architectural Traceability

Architectural decisions should be traceable to
functional and non-functional requirements.

Applicable architecture artifacts may include:

- Architecture Decision Records.
- System architecture diagrams.
- UML use case diagrams.
- UML class diagrams.
- UML sequence diagrams.
- Component diagrams.
- Deployment diagrams.
- Entity Relationship Diagrams.
- API specifications.

Architecture artifacts should reference relevant
Requirement IDs.

A single architectural decision may support
multiple requirements.

## 19. Database Traceability

Database entities and relationships should be
traceable to applicable requirements.

Traceability may include:

- Entity names.
- Database tables.
- Relationships.
- Primary keys.
- Foreign keys.
- Unique constraints.
- Validation constraints.
- Database indexes.
- Database migrations.
- Data integrity requirements.

Database changes must be associated with their
corresponding requirements or approved technical
decisions.

Database migrations should be version-controlled
and traceable to implementation changes.

## 20. Implementation Traceability

Implementation artifacts should reference their
corresponding requirements when appropriate.

Relevant artifacts may include:

- Frontend components.
- Backend services.
- API endpoints.
- Database models.
- Mathematical algorithms.
- Mathematical resource components.
- Validation functions.
- Authentication services.
- Authorization services.
- Learning analytics services.

Traceability may be maintained through:

- GitHub Issues.
- Branch names.
- Commit references.
- Pull requests.
- Technical documentation.
- Test documentation.

Requirement identifiers should not be duplicated
unnecessarily throughout the source code.

Traceability mechanisms should remain maintainable.

## 21. Version Control Traceability

Development branches should reference their
corresponding User Story when applicable.

Example:

feature/US-02.01-teacher-registration

Commit messages should describe the implemented
changes clearly.

Example:

feat(auth): implement teacher registration

Commit bodies or pull requests should reference
the corresponding Requirement ID and GitHub Issue.

Pull requests should provide:

- Related Requirement ID.
- Related GitHub Issue.
- Description of changes.
- Acceptance criteria verification.
- Testing evidence.
- Related defects.
- Known limitations.

## 22. Defect Traceability

Every significant software defect should be
documented and traceable.

Defect records should include:

- Unique defect identifier or GitHub Issue number.
- Affected User Story.
- Affected requirement when known.
- Related acceptance criterion when applicable.
- Related Test Case ID when applicable.
- Defect description.
- Steps to reproduce.
- Expected behavior.
- Actual behavior.
- Severity.
- Supporting evidence.
- Resolution status.
- Corrective implementation.
- Retest results.

Defects may affect multiple requirements.

Corrected defects must be retested.

Relevant regression tests should be performed
to verify that the correction has not introduced
additional defects.

## 23. Mathematical Traceability

Mathematical functionality requires traceability
beyond conventional software requirements.

Applicable mathematical artifacts may include:

- Mathematical concepts.
- Mathematical properties.
- Mathematical algorithms.
- Mathematical representations.
- Equivalent mathematical solutions.
- Numerical precision requirements.
- Mathematical boundary conditions.
- Validation rules.
- Mathematical explanations.

Mathematical requirements should be traceable
to their implementation and correctness tests.

Example:

User Story:
US-07.04 - Interactive Mathematical Bar Models.

Mathematical requirement:
The bar model must preserve the numerical
relationship represented by its segments.

Verification:
Test valid and invalid segment relationships,
equivalent representations, and relevant
boundary conditions.

This example is illustrative and does not
establish an approved functional requirement.

## 24. Pedagogical Traceability

Educational functionality must be traceable to
its intended learning purpose.

Applicable curricular and pedagogical elements
include:

- Curriculum version.
- Educational grade level.
- Mathematical strand.
- Learning Objective.
- Assessment indicators.
- Mathematical skills.
- Cognitive processes.
- Learning trajectory.
- Learning activities.
- Assessment questions.
- Expected learning evidence.
- Pedagogical validation.

Curricular identifiers and software requirement
identifiers must remain distinguishable.

A Learning Objective may be supported by multiple
activities and software requirements.

A reusable mathematical resource may support
multiple Learning Objectives.

These relationships must not be restricted to
one-to-one associations.

## 25. Mathematical Skills Traceability

The platform recognizes four mathematical skills:

- Representar.
- Modelar.
- Resolver problemas.
- Argumentar y comunicar.

Learning activities and assessment questions
should be traceable to their applicable
mathematical skills.

Skill classification should reflect the actual
mathematical activity performed by the student.

Mathematical skills must remain distinguishable
from cognitive processes.

## 26. Cognitive Process Traceability

Applicable learning activities and assessment
questions should be traceable to their cognitive
process classifications.

Trayectoria Matemática uses an adapted classification
based on Bloom's revised taxonomy.

The platform recognizes five cognitive processes:

- Comprender.
- Aplicar.
- Analizar.
- Evaluar.
- Crear.

Although Recordar belongs to Bloom's revised taxonomy,
it is not included as a separate cognitive
classification within Trayectoria Matemática.

Cognitive classification must reflect the
actual cognitive demand of the activity.

Classification must not depend exclusively
on the verb used in an instruction.

Mathematical skills and cognitive processes
represent separate classification dimensions.
## 27. Learning Evidence Traceability

Learning evidence should be traceable to
the educational activity or assessment
that generated it.

Applicable relationships include:

- Student.
- Course.
- Learning Objective.
- Activity or assessment version.
- Mathematical skill.
- Cognitive process.
- Student attempt.
- Student response.
- Mathematical validation result.
- Assessment result.
- Feedback.
- Recorded learning evidence.

Learning activity evidence must remain
distinguishable from formal assessment results.

Missing evidence must not be interpreted
as zero achievement.

Historical learning evidence must remain
associated with the relevant activity or
assessment version.

Sensitive student information must not be
included in public GitHub Issues, test
documentation, or repository files.

## 28. Requirements Traceability Matrix

The Requirements Traceability Matrix, or RTM,
provides a structured representation of
relationships between requirements and
their verification artifacts.

The RTM should support:

- Requirements coverage analysis.
- Acceptance criteria coverage analysis.
- Test coverage analysis.
- Implementation coverage analysis.
- Defect impact analysis.
- Release readiness evaluation.
- Requirements change management.

The matrix should be maintained incrementally
as requirements are refined and implemented.

The RTM must not be treated as evidence that
testing has occurred unless corresponding
test execution records exist.

## 29. Traceability Matrix Structure

The proposed RTM includes:

- Epic ID.
- User Story ID.
- Functional Requirement ID.
- Non-Functional Requirement ID when applicable.
- Acceptance Criterion ID.
- GitHub Issue number.
- Design artifact reference.
- Implementation reference.
- Test Case ID.
- Test execution reference.
- Test result.
- Defect reference.
- Pull request reference.
- Release version.

A requirement may require multiple matrix
entries when it is associated with multiple
acceptance criteria or test cases.

Repeated identifiers must not cause
requirements to be double-counted.

## 30. Traceability Matrix Example

The following example illustrates the
proposed structure.

It does not represent executed tests or
completed functionality.

| User Story | Requirement | Acceptance Criterion | Test Case | Result |
| --- | --- | --- | --- | --- |
| US-02.01 | FR-US-02.01-001 | AC-US-02.01-001 | TC-US-02.01-001 | Not Run |
| US-02.01 | FR-US-02.01-001 | AC-US-02.01-001 | TC-US-02.01-002 | Not Run |
| US-02.01 | FR-US-02.01-002 | AC-US-02.01-002 | TC-US-02.01-003 | Not Run |

The final identifiers and relationships must
be established using the approved requirements
and test case documentation.

## 31. Requirements Coverage Metrics

Coverage metrics should be calculated using
unique identifiers and an explicitly defined scope.

### 31.1 Requirements Design Coverage

Requirements Design Coverage (%) =

(Number of applicable requirements linked to
approved design artifacts / Total number of
applicable requirements) x 100

### 31.2 Requirements Implementation Coverage

Requirements Implementation Coverage (%) =

(Number of applicable requirements implemented
with supporting evidence / Total number of
applicable requirements) x 100

### 31.3 Requirements Test Design Coverage

Requirements Test Design Coverage (%) =

(Number of testable requirements linked to
appropriate test cases / Total number of
testable requirements) x 100

### 31.4 Acceptance Criteria Coverage

Acceptance Criteria Coverage (%) =

(Number of applicable acceptance criteria
linked to verification cases / Total number
of applicable acceptance criteria) x 100

### 31.5 Test Execution Coverage

Test Execution Coverage (%) =

(Number of required test cases with a
recorded execution attempt / Total number
of required test cases) x 100

### 31.6 Test Pass Rate

Test Pass Rate (%) =

(Number of required test cases with a
current Passed result / Total number of
required test cases with a current Passed
or Failed result) x 100

Blocked and unexecuted tests must be
reported separately.

### 31.7 Verified Requirements Coverage

Verified Requirements Coverage (%) =

(Number of applicable requirements for which
all required verification activities have
passed / Total number of applicable
requirements) x 100

Coverage metrics must not be interpreted
as proof of complete software quality.

When a denominator is zero, the corresponding
metric must be reported as Not Applicable
rather than automatically reported as 100%.

## 32. Requirements Change Management

Requirements may change as additional
information becomes available.

Changes may result from:

- Stakeholder feedback.
- Curricular changes.
- Pedagogical improvements.
- Architectural decisions.
- Technical limitations.
- Security requirements.
- Identified defects.
- Testing results.
- Operational requirements.

Significant changes must be documented.

Change records should include:

- Affected Requirement ID.
- Description of the change.
- Reason for the change.
- Previous requirement version.
- Updated requirement version.
- Affected acceptance criteria.
- Affected implementation components.
- Affected test cases.
- Estimated development impact.
- Approval or decision record.

## 33. Change Impact Analysis

Before implementing significant requirements
changes, affected artifacts should be identified.

Impact analysis should consider:

- Related User Stories.
- Dependent requirements.
- Architectural components.
- Database entities.
- API contracts.
- User interfaces.
- Mathematical algorithms.
- Curricular classifications.
- Learning activities.
- Assessment questions.
- Historical learning evidence.
- Test cases.
- Existing software releases.

Affected tests must be reviewed and repeated
when previous results are no longer valid.

## 34. Release Traceability

Software releases should be traceable to
their included functionality.

Release documentation should identify:

- Release version.
- Included User Stories.
- Implemented requirements.
- Corrected defects.
- Related pull requests.
- Database migrations.
- Verification evidence.
- Known limitations.
- Deployment requirements.

A completed User Story may be integrated
before being included in a production release.

Completion and production deployment must
remain distinguishable.

## 35. GitHub Project Integration

GitHub Projects provides high-level
requirements traceability through:

- Requirement ID.
- Item Type.
- Status.
- Priority.
- Story Points.
- Sprint.
- Test Status.
- Parent issue relationships.
- Linked pull requests.

GitHub Projects supports management-level
visibility.

Detailed requirement-to-test relationships
and execution evidence may be maintained
in version-controlled documentation and
testing artifacts.

GitHub Projects must not be treated as
a replacement for detailed test evidence.

## 36. Definition of Ready Integration

Before a User Story becomes Ready:

- [ ] A unique Requirement ID exists.
- [ ] The parent Epic is identified.
- [ ] Functional requirements are documented.
- [ ] Applicable non-functional requirements
      are identified.
- [ ] Acceptance criteria are defined.
- [ ] Preliminary test scenarios are identified.
- [ ] Relevant dependencies are documented.
- [ ] Requirements are sufficiently traceable
      to support development.

## 37. Definition of Done Integration

Before a User Story becomes Done:

- [ ] Applicable requirements are implemented.
- [ ] Acceptance criteria are verified.
- [ ] Required test cases are traceable.
- [ ] Required test results are recorded.
- [ ] Verification evidence identifies the
      tested software version.
- [ ] Relevant defects are documented.
- [ ] Blocking defects are resolved.
- [ ] Required retesting is completed.
- [ ] Implementation references are available.
- [ ] Pull requests are linked when applicable.
- [ ] Relevant documentation is updated.

Traceability requirements must remain consistent
with the project Definition of Done.

## 38. Traceability Responsibilities

During individual development, the developer
is responsible for maintaining traceability
across project artifacts.

When additional participants become involved,
responsibilities may be distributed among:

- Product Owner.
- Developers.
- Software testers.
- Technical reviewers.
- Educational specialists.
- Stakeholders.

Responsibility assignments should be documented
when the project team expands.

Self-review must not be represented as
independent verification.

## 39. Traceability Automation

Traceability automation may be introduced
incrementally.

Potential automation includes:

- Requirement identifier validation.
- Duplicate identifier detection.
- Missing parent relationship detection.
- GitHub Issue synchronization.
- Requirements documentation validation.
- Test case reference validation.
- Automated test result reporting.
- Traceability matrix generation.
- Requirements coverage reporting.
- Release documentation generation.

Automation must be verified before being
relied upon for quality decisions.

Automated traceability checks do not replace
mathematical or pedagogical validation.

## 40. Traceability Rules

- Maintain stable requirement identifiers.
- Preserve historical requirements.
- Document significant requirements changes.
- Maintain parent-child relationships.
- Link requirements to acceptance criteria.
- Link acceptance criteria to verification cases.
- Preserve test execution evidence.
- Associate evidence with tested versions.
- Link defects to affected requirements.
- Maintain implementation traceability.
- Avoid duplicate requirements.
- Avoid double-counting coverage.
- Protect sensitive educational information.
- Distinguish planned tests from executed tests.
- Distinguish completed functionality from
  production deployment.

## 41. Continuous Improvement

The requirements traceability strategy will
be evaluated during Sprint Retrospectives.

Improvements may be introduced based on:

- Missing requirements.
- Incomplete acceptance criteria.
- Requirements-related defects.
- Missing test coverage.
- Requirements changes.
- Architectural changes.
- Mathematical errors.
- Pedagogical inconsistencies.
- Documentation difficulties.
- Traceability automation results.
- Lessons learned during development.