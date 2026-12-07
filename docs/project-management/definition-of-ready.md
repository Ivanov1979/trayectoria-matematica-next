# Definition of Ready (DoR)

## 1. Purpose

The Definition of Ready establishes the conditions
a User Story must satisfy before entering active
development in Trayectoria Matemática.

Its purpose is to reduce uncertainty, prevent
requirements-related defects, identify dependencies,
and support effective Sprint Planning.

The Definition of Ready supports:

- Requirements Engineering.
- Product Backlog Refinement.
- Shift-Left Testing.
- Risk Management.
- Requirements Traceability.
- Software Quality Assurance.
- Effective Sprint Planning.

The Definition of Ready is a project-specific
agreement that supports the development methodology.

## 2. Scope

The Definition of Ready applies to all User Stories
in the Product Backlog.

The criteria must be evaluated during Product
Backlog Refinement.

Readiness must be evaluated according to the
nature, complexity, and risks of each User Story.

Technical and educational User Stories may require
different readiness criteria.

Only applicable criteria are mandatory.

A User Story does not need to contain every
implementation detail before becoming Ready.

However, sufficient information must be available
to support reliable planning, estimation,
implementation, and verification.

## 3. Requirements Identification

- [ ] The User Story has a unique Requirement ID.
- [ ] The User Story belongs to an appropriate Epic.
- [ ] The User Story exists in GitHub Issues.
- [ ] The User Story is included in GitHub Projects.
- [ ] The purpose and expected value are clearly defined.
- [ ] The corresponding requirements documentation
      is available.
- [ ] Relevant relationships with other User Stories
      are identified.
- [ ] Existing requirement identifiers are preserved.

Requirements identification must remain consistent
with the Requirements Traceability document.

## 4. Functional Requirements

- [ ] Functional requirements are clearly documented.
- [ ] Expected system behavior is defined.
- [ ] Relevant user roles are identified.
- [ ] Business and pedagogical rules are documented
      when applicable.
- [ ] Requirements are consistent and understandable.
- [ ] Critical ambiguities have been resolved.
- [ ] The scope of the User Story is clearly defined.
- [ ] Relevant inputs and expected outputs are identified.
- [ ] Relevant validation rules are identified.
- [ ] Expected behavior under invalid conditions
      is defined when applicable.
- [ ] Requirements are traceable to the corresponding
      User Story.

Functional requirements should describe what
the system must accomplish.

Implementation details should remain flexible
when they do not affect required behavior,
architectural constraints, or mandatory
quality requirements.

## 5. Acceptance Criteria

- [ ] Acceptance criteria are documented.
- [ ] Acceptance criteria are measurable and testable.
- [ ] Expected results are clearly defined.
- [ ] Relevant alternative scenarios are identified.
- [ ] Relevant error scenarios are identified.
- [ ] Relevant boundary conditions are identified.
- [ ] Acceptance criteria align with functional requirements.
- [ ] Applicable non-functional requirements have
      corresponding verification conditions.
- [ ] Acceptance criteria can be associated with
      preliminary test scenarios.

Acceptance criteria must describe observable
and verifiable conditions.

Subjective expressions must be clarified when
they prevent objective verification.

Acceptance criteria may use the Given-When-Then
format when appropriate.

Example:

Given a registered user with valid credentials,

When the user submits the login form,

Then the system authenticates the user and
provides access according to the user's role.

This example is illustrative and does not
establish an approved acceptance criterion.

## 6. Non-Functional Requirements

Relevant non-functional requirements must be identified
before implementation.

These may include:

- [ ] Security and authorization.
- [ ] Performance.
- [ ] Accessibility.
- [ ] Usability.
- [ ] Reliability.
- [ ] Maintainability.
- [ ] Data integrity.
- [ ] Data privacy.
- [ ] Responsive design.
- [ ] Scalability.
- [ ] Compatibility.
- [ ] Recoverability.

Only applicable requirements are mandatory.

Relevant non-functional requirements should
include measurable conditions when possible.

Cross-cutting non-functional requirements
must be identified when they apply to the
User Story.

Mandatory quality requirements must not be
excluded solely to reduce implementation effort.

## 7. Technical Readiness

- [ ] Relevant architectural decisions are identified.
- [ ] Technical dependencies are documented.
- [ ] Required database entities are identified
      when applicable.
- [ ] Required external services are identified
      when applicable.
- [ ] Required development tools are available.
- [ ] Major technical risks are identified.
- [ ] Relevant technical constraints are documented.
- [ ] Dependencies that prevent reliable development
      planning have been resolved.
- [ ] Remaining dependencies have a documented
      implementation sequence and mitigation plan.

Detailed implementation decisions may be completed
during development when they do not prevent reliable
planning.

### 7.1 Dependency Management

Dependencies between User Stories must be identified
during Product Backlog Refinement.

Dependencies may include:

- Architectural dependencies.
- Database dependencies.
- Authentication dependencies.
- Authorization dependencies.
- API dependencies.
- User interface dependencies.
- Mathematical resource dependencies.
- Curricular data dependencies.
- External service dependencies.
- Testing environment dependencies.

Dependencies between User Stories within the same
Sprint may be accepted when:

- The implementation sequence is clearly defined.
- The required effort has been considered.
- The dependencies are sufficiently understood.
- Relevant risks have been evaluated.
- A mitigation plan is available when necessary.
- The Sprint Goal remains achievable.

A User Story must not enter active implementation
while an unresolved dependency prevents its
development.

### 7.2 Readiness for Sprint Planning

A User Story may be considered Ready for Sprint
Planning when its requirements, acceptance criteria,
estimated effort, risks, and dependencies are
sufficiently understood.

A Ready User Story may have a planned dependency
on another User Story.

Such dependencies must be documented and considered
during Sprint Planning.

Being Ready does not automatically indicate that
the User Story has been selected for a Sprint.

### 7.3 Readiness for Active Implementation

Before moving a User Story from Ready to In Progress:

- [ ] The User Story has been selected for development.
- [ ] Its readiness criteria remain valid.
- [ ] Required implementation prerequisites are available.
- [ ] No unresolved dependency prevents implementation.
- [ ] Required development resources are available.

If a dependency prevents implementation, the
User Story must not enter In Progress until
the dependency has been resolved.

## 8. Pedagogical Readiness

For educational User Stories, the following criteria
must be evaluated when applicable:

- [ ] The curricular Learning Objective is identified.
- [ ] The educational grade level is identified.
- [ ] The mathematical strand is identified.
- [ ] The relevant curriculum version is identified.
- [ ] Relevant assessment indicators are identified.
- [ ] Mathematical skills are identified.
- [ ] Relevant cognitive processes are identified.
- [ ] Mathematical content is correct.
- [ ] Expected learning outcomes are defined.
- [ ] Pedagogical interactions are clearly described.
- [ ] Expected student feedback is defined.
- [ ] Learning evidence requirements are identified.
- [ ] Assessment and practice rules are distinguished.
- [ ] Relevant mathematical representations are identified.
- [ ] Expected mathematical solutions are identified.
- [ ] Relevant pedagogical validation criteria
      are defined.

Pedagogical requirements must be consistent with the
educational purpose of Trayectoria Matemática.

### 8.1 Mathematical Readiness

Mathematical functionality should be sufficiently
understood before implementation.

Applicable criteria include:

- [ ] Mathematical concepts are clearly defined.
- [ ] Relevant mathematical properties are identified.
- [ ] Expected mathematical procedures are identified.
- [ ] Mathematical notation is defined.
- [ ] Valid and invalid mathematical solutions
      are identified.
- [ ] Equivalent mathematical solutions are identified
      when applicable.
- [ ] Mathematical boundary conditions are identified.
- [ ] Mathematical validation rules are defined.
- [ ] Relevant numerical precision requirements
      are identified.

Mathematical correctness must be considered
during requirements analysis rather than only
after implementation.

### 8.2 Curricular Traceability

Educational requirements should be traceable to
their intended curricular purpose.

Applicable relationships include:

- Educational grade level.
- Mathematical strand.
- Learning Objective.
- Assessment indicator.
- Mathematical skill.
- Cognitive process.
- Learning activity.
- Expected learning evidence.

Mathematical skills and cognitive processes
must remain distinguishable.

A reusable mathematical resource may support
multiple Learning Objectives.

Generic mathematical resources do not require
an exclusive association with a single
Learning Objective.

### 8.3 Learning and Assessment Readiness

When applicable, the User Story must distinguish
between:

- Learning activities.
- Diagnostic assessment.
- Formative assessment.
- Summative assessment.
- Personalized reinforcement.

The purpose of the activity or assessment
must be clearly defined.

Relevant requirements may include:

- Student interactions.
- Feedback mechanisms.
- Retry conditions.
- Mathematical validation.
- Scoring rules.
- Learning evidence.
- Assessment results.
- Teacher validation.
- AI assistance conditions.

Learning activities designed for practice
must not automatically generate formal grades.

Assessment requirements must define applicable
scoring, publication, and evidence rules.

## 9. Testing Readiness

Shift-Left Testing begins before implementation
through requirements verification, test planning,
and preliminary test design.

- [ ] Preliminary test scenarios are documented.
- [ ] Expected test results are defined.
- [ ] Relevant positive scenarios are identified.
- [ ] Relevant negative scenarios are identified.
- [ ] Relevant boundary conditions are identified.
- [ ] Required test data is identified.
- [ ] Applicable testing categories are identified.
- [ ] Test scenarios are traceable to acceptance criteria.
- [ ] Relevant testing risks are identified.
- [ ] Required testing environments are identified.
- [ ] Applicable mathematical verification scenarios
      are identified.
- [ ] Applicable pedagogical validation scenarios
      are identified.

### 9.1 Applicable Testing Categories

Applicable testing categories may include:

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

Not every User Story requires every testing category.

Testing categories must be selected according
to the requirements and associated risks.

### 9.2 Preliminary Test Design

Preliminary test scenarios should identify:

- Related Requirement ID.
- Related acceptance criterion.
- Test objective.
- Relevant preconditions.
- Required test data.
- Expected behavior.
- Expected result.
- Applicable test category.

Detailed test cases may be completed during
development when preliminary scenarios provide
sufficient information for reliable planning.

### 9.3 Test Execution Readiness

A User Story does not need to have completed
test execution before becoming Ready.

The Definition of Ready requires sufficient
test preparation to support implementation
and subsequent verification.

Test execution must begin as early as applicable
implementation artifacts become available.

Missing test execution results must not be
interpreted as successful verification.

### 9.4 Test Data and Privacy

Required test data should be identified
before implementation.

Test data may include:

- Valid input values.
- Invalid input values.
- Boundary values.
- Representative user scenarios.
- Synthetic student records.
- Mathematical expressions.
- Expected assessment results.

Sensitive student information must not be
included in repository files, public issues,
or inappropriate testing environments.

Synthetic or appropriately anonymized data
should be used whenever possible.

## 10. Prioritization and Estimation

- [ ] The User Story has an assigned priority.
- [ ] Story Points have been estimated.
- [ ] Implementation complexity is understood.
- [ ] Testing effort has been considered.
- [ ] Documentation effort has been considered.
- [ ] Dependencies and uncertainty have been considered.
- [ ] Mathematical verification effort has been
      considered when applicable.
- [ ] Pedagogical validation effort has been
      considered when applicable.
- [ ] The User Story is small enough to be completed
      within a Sprint.

Large User Stories should be divided into smaller
deliverable requirements when necessary.

### 10.1 Priority

The project uses the following priority levels:

- Critical.
- High.
- Medium.
- Low.

Priority represents the relative importance
of the User Story.

Priority must remain distinguishable from
implementation effort.

### 10.2 Story Points

The project uses the following Fibonacci-based
estimation scale:

- 1.
- 2.
- 3.
- 5.
- 8.
- 13.

Story Points represent relative effort,
complexity, uncertainty, and risk.

Estimation must consider the complete effort
required to satisfy the Definition of Done.

Story Points must not be interpreted as
a direct conversion to development hours.

User Stories estimated at 13 Story Points
should be reviewed for possible decomposition.

Estimation must remain consistent with the
Estimation Guidelines document.

## 11. INVEST Principles

User Stories should be evaluated using the INVEST
principles.

### Independent

The User Story should minimize unnecessary dependencies
on other User Stories.

Necessary dependencies must be documented
and managed.

### Negotiable

Implementation details should remain open to discussion
and refinement when appropriate.

Mandatory requirements and quality constraints
must remain protected.

### Valuable

The User Story should provide educational, technical,
operational, or user value.

### Estimable

The development effort should be sufficiently understood
to support estimation.

Relevant risks and uncertainties must be considered.

### Small

The User Story should be appropriately sized for
incremental development.

### Testable

The User Story should have verifiable acceptance criteria.

Expected behavior and applicable quality requirements
must be sufficiently defined to support verification.

## 12. GitHub Project Requirements

Before moving a User Story to Ready, the following
fields must be configured:

- Requirement ID.
- Item Type.
- Priority.
- Story Points.
- Status.
- Test Status.

### 12.1 Requirement ID

The Requirement ID must correspond to the
documented User Story.

Existing identifiers must remain stable.

### 12.2 Item Type

The Item Type must be set to User Story.

### 12.3 Priority

An appropriate priority must be assigned
according to the project prioritization rules.

### 12.4 Story Points

An estimate must be assigned according to
the Estimation Guidelines document.

### 12.5 Status

The User Story must remain in Backlog until
all applicable Definition of Ready criteria
have been satisfied.

After readiness has been confirmed, the Status
may be updated to Ready.

### 12.6 Test Status

The Test Status must reflect the actual
verification state of the User Story.

For a new User Story without executed tests,
the initial Test Status is Not Started.

Completing preliminary test design does not
indicate that test execution has been completed.

Existing valid test evidence must not be
discarded solely because a User Story
undergoes refinement.

### 12.7 Sprint Assignment

Sprint assignment is performed during Sprint Planning
and is not required for a User Story to become Ready.

Ready User Stories may remain unassigned until
selected according to priority, dependencies,
available capacity, and the Sprint Goal.

## 13. Approval and Status Transition

A User Story may transition from Backlog to Ready
when all applicable Definition of Ready criteria
have been satisfied.

Non-applicable criteria should be identified and
justified when necessary.

If important requirements change, the User Story
must be evaluated again.

A User Story may return from Ready to Backlog if
additional refinement is required.

### 13.1 Readiness Verification

Before approving a User Story as Ready:

- [ ] Requirements identification is complete.
- [ ] Functional requirements are sufficiently defined.
- [ ] Acceptance criteria are verifiable.
- [ ] Applicable non-functional requirements
      are identified.
- [ ] Technical dependencies are understood.
- [ ] Applicable pedagogical requirements are defined.
- [ ] Preliminary test scenarios are available.
- [ ] Priority and Story Points are assigned.
- [ ] Relevant risks are documented.
- [ ] GitHub Project fields are configured.

### 13.2 Readiness Decision

The readiness decision should identify:

- Requirement ID.
- Readiness evaluation date.
- Responsible person.
- Applicable criteria.
- Outstanding dependencies.
- Relevant risks.
- Readiness decision.

Readiness decisions may be recorded in
the corresponding GitHub Issue or
version-controlled project documentation.

### 13.3 Readiness Reassessment

A User Story must be reassessed when significant
changes affect:

- Functional requirements.
- Non-functional requirements.
- Acceptance criteria.
- Architectural decisions.
- Technical dependencies.
- Mathematical requirements.
- Pedagogical requirements.
- Testing requirements.
- Estimated effort.
- Identified risks.

Previous readiness decisions must not be
automatically considered valid after
significant requirements changes.

### 13.4 Relationship with the Definition of Done

The Definition of Ready establishes the
conditions required to prepare a User Story
for development.

The Definition of Done establishes the
conditions required to consider a User Story
complete.

Satisfying the Definition of Ready does not
indicate that the User Story has been
implemented, tested, validated, or completed.

Both documents must remain consistent with
the Development Workflow.

## 14. Continuous Improvement

The Definition of Ready will be reviewed during
Sprint Retrospectives and improved based on:

- Requirements-related defects.
- Development bottlenecks.
- Estimation accuracy.
- Testing difficulties.
- Technical risks.
- Dependency-related delays.
- Missing acceptance criteria.
- Mathematical errors.
- Pedagogical feedback.
- Requirements traceability difficulties.
- Lessons learned during development.

Changes to the Definition of Ready must
be documented and version-controlled.

The Definition of Ready should remain
practical and proportionate to the
complexity of the project.

Its purpose is to improve development
readiness rather than create unnecessary
administrative work.
