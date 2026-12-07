# Estimation Guidelines

## 1. Purpose

This document establishes the estimation guidelines
for Trayectoria Matemática.

Its purpose is to support effective Product Backlog
Refinement, Sprint Planning, prioritization, capacity
management, and incremental software development.

Estimation should consider the complete effort required
to satisfy the Definition of Done.

## 2. Scope

These guidelines apply to all User Stories included
in the Product Backlog.

Estimation is performed during Product Backlog
Refinement and reviewed when significant changes
affect the scope or complexity of a requirement.

Epics are decomposed into User Stories before detailed
development estimation.

## 3. Relative Estimation

The project uses Story Points as a relative measure
of development effort.

Story Points represent a combination of:

- Implementation complexity.
- Amount of work.
- Testing effort.
- Technical uncertainty.
- Dependencies.
- Documentation effort.
- Mathematical validation.
- Pedagogical validation.

Story Points do not represent a fixed number of
hours or days.

## 4. Fibonacci Estimation Scale

The project adopts a Fibonacci-based estimation scale.

Available values:

- 1 Story Point.
- 2 Story Points.
- 3 Story Points.
- 5 Story Points.
- 8 Story Points.
- 13 Story Points.

The increasing distance between values reflects
the increasing uncertainty associated with larger
User Stories.

## 5. Estimation Categories

### 5.1 One Story Point

Very small development effort.

Typical characteristics:

- Clearly understood requirements.
- Minimal implementation complexity.
- Limited dependencies.
- Limited testing effort.
- Minimal uncertainty.

Examples:

- Minor configuration changes.
- Small documentation updates.
- Simple interface text corrections.

### 5.2 Two Story Points

Small development effort.

Typical characteristics:

- Clearly defined functionality.
- Limited implementation changes.
- Few dependencies.
- Simple verification requirements.

Examples:

- Simple reusable components.
- Basic input validation.
- Minor interface improvements.

### 5.3 Three Story Points

Moderate development effort.

Typical characteristics:

- Well-understood requirements.
- Multiple implementation steps.
- Some technical dependencies.
- Relevant unit and functional testing.

Examples:

- Basic CRUD functionality.
- Simple mathematical resources.
- Small API endpoints.

### 5.4 Five Story Points

Medium development effort.

Typical characteristics:

- Multiple software components.
- Frontend and backend interactions.
- Database integration.
- Several testing scenarios.
- Moderate technical uncertainty.

Examples:

- Course creation workflows.
- Learning activity assignments.
- Interactive mathematical components.

### 5.5 Eight Story Points

Large development effort.

Typical characteristics:

- Complex functional requirements.
- Multiple technical dependencies.
- Significant integration requirements.
- Extensive verification and validation.
- Increased implementation uncertainty.

Examples:

- Assessment construction workflows.
- Complex mathematical resource engines.
- Learning analytics functionality.

### 5.6 Thirteen Story Points

Very large development effort.

Typical characteristics:

- Significant architectural complexity.
- Multiple interconnected components.
- High uncertainty.
- Extensive testing requirements.
- Significant technical or pedagogical risks.

User Stories estimated at thirteen Story Points
must be reviewed for possible decomposition.

If a User Story cannot reasonably satisfy the
Definition of Done within a Sprint, it must be
refined into smaller deliverable requirements.

## 6. Estimation Factors

### 6.1 Functional Complexity

Consider:

- Number of functional requirements.
- Business rules.
- User interactions.
- Alternative scenarios.
- Error handling.
- Acceptance criteria.

### 6.2 Technical Complexity

Consider:

- Architectural changes.
- Frontend implementation.
- Backend implementation.
- API development.
- Database changes.
- External service integration.
- State management.
- Data persistence.

### 6.3 Testing Effort

Consider:

- Unit testing.
- Integration testing.
- End-to-end testing.
- Regression testing.
- Security testing.
- Accessibility testing.
- Performance testing.
- User Acceptance Testing.

Only applicable testing activities should be
included in the estimation.

### 6.4 Mathematical Complexity

For mathematical resources, consider:

- Mathematical algorithms.
- Mathematical representations.
- Equivalent solutions.
- Mathematical boundary conditions.
- Numerical precision.
- Dynamic parameter generation.
- Mathematical correctness verification.

### 6.5 Pedagogical Complexity

For educational functionality, consider:

- Curricular alignment.
- Assessment indicators.
- Mathematical skills.
- Cognitive processes.
- Learning progression.
- Student feedback.
- Learning evidence.
- Teacher validation.

### 6.6 Technical Uncertainty

Consider:

- Unfamiliar technologies.
- Unresolved architectural decisions.
- External dependencies.
- Integration risks.
- Incomplete requirements.
- Unknown performance characteristics.

Significant uncertainty should be reduced through
refinement or focused technical investigation.

## 7. Estimation Procedure

The following procedure should be used during
Product Backlog Refinement.

1. Review the User Story.
2. Review its functional requirements.
3. Review its acceptance criteria.
4. Identify applicable non-functional requirements.
5. Identify technical dependencies.
6. Identify mathematical and pedagogical requirements.
7. Identify required testing activities.
8. Evaluate implementation complexity.
9. Evaluate uncertainty and technical risks.
10. Compare the User Story with reference stories.
11. Assign an appropriate Story Point value.
12. Record the estimation in GitHub Projects.
13. Review the Definition of Ready.

Estimation must include all work necessary to satisfy
the applicable Definition of Done criteria.

## 8. Reference User Stories

Relative estimation should use previously estimated
User Stories as reference points.

Reference stories should be:

- Clearly understood.
- Appropriately refined.
- Representative of different complexity levels.
- Supported by measurable acceptance criteria.

Reference estimates may be adjusted during the
initial calibration period.

Completed User Stories should provide additional
evidence for improving future estimations.

## 9. Planning Poker

Planning Poker may be used when multiple developers
participate in the estimation process.

Participants independently select an estimate.

Differences in estimates are discussed to identify:

- Different interpretations of requirements.
- Hidden dependencies.
- Technical risks.
- Missing acceptance criteria.
- Testing requirements.

During individual development, estimation should
use structured comparison with reference stories.

Individual estimation must not be represented as
a collaborative Planning Poker session.

## 10. Priority Classification

Priority and Story Points represent different
dimensions of a User Story.

Priority represents importance and urgency.

Story Points represent relative development effort.

A high-priority User Story may have a small estimate,
while a low-priority User Story may have a large estimate.

### 10.1 Critical

Requirements essential to:

- System operation.
- Security.
- Data integrity.
- Critical architectural dependencies.
- Prevention of severe operational failures.

### 10.2 High

Requirements that provide significant value or
enable important dependent functionality.

Examples:

- Authentication.
- Authorization.
- Essential curricular functionality.
- Core learning workflows.

### 10.3 Medium

Requirements that provide meaningful value but
do not immediately block essential functionality.

### 10.4 Low

Requirements that provide additional improvements
or functionality that can reasonably be deferred.

Priority must be reviewed when dependencies,
risks, or stakeholder needs change.

## 11. Product Backlog Ordering

Product Backlog ordering should consider:

- Educational value.
- User value.
- Technical dependencies.
- Security risks.
- Architectural requirements.
- Implementation readiness.
- Operational needs.
- Available development capacity.

Priority is an input to backlog ordering but
does not automatically determine the complete order.

## 12. Sprint Capacity

Sprint capacity represents the development effort
that can reasonably be undertaken during a Sprint.

Capacity planning should consider:

- Available development time.
- Teaching and professional responsibilities.
- Other project commitments.
- Holidays and absences.
- Maintenance activities.
- Unexpected technical work.

Sprint capacity must not be determined solely
by the number of available calendar days.

## 13. Sprint Velocity

Velocity represents the total Story Points of
User Stories completed during a Sprint.

Only User Stories satisfying the Definition of Done
are included in completed velocity.

Incomplete User Stories do not contribute partial
Story Points to completed velocity.

Velocity should be used to support forecasting
and future Sprint Planning.

Velocity must not be used as:

- An individual productivity score.
- A performance evaluation metric.
- A guaranteed delivery commitment.
- A comparison between unrelated development teams.

## 14. Initial Sprint Estimation

The project does not yet have established
development velocity.

Initial Sprint Planning must therefore use
conservative capacity assumptions.

Historical velocity will be established through
completed Sprints.

Future Sprint forecasts should be adjusted based on:

- Completed Story Points.
- Available development capacity.
- Unexpected technical work.
- Testing effort.
- Identified development bottlenecks.

## 15. Re-estimation

A User Story may require re-estimation when:

- Functional requirements change.
- Acceptance criteria change.
- New dependencies are identified.
- Technical uncertainty increases.
- Architectural decisions change.
- Significant testing requirements are discovered.
- The User Story is decomposed.

Significant estimation changes should be documented.

Original estimates should be preserved when
necessary for historical analysis.

Estimates must not be modified retrospectively
solely to improve reported Sprint velocity.

## 16. GitHub Project Configuration

The following GitHub Project fields support
estimation and planning:

- Requirement ID.
- Item Type.
- Priority.
- Story Points.
- Sprint.
- Status.
- Test Status.

Story Points must be recorded in the Story Points
field.

Priority must be recorded independently in the
Priority field.

Sprint assignment is performed during Sprint Planning.

User Stories must satisfy the applicable Definition
of Ready criteria before being selected for development.

## 17. Estimation Rules

- Estimate User Stories rather than entire Epics.
- Use relative estimation.
- Include implementation and testing effort.
- Include applicable documentation effort.
- Include mathematical and pedagogical validation.
- Identify uncertainty before assigning estimates.
- Refine excessively large User Stories.
- Do not equate Story Points with hours.
- Do not assign estimates solely from priority.
- Do not count incomplete stories as completed velocity.
- Avoid double-counting parent stories and their tasks.

## 18. Continuous Improvement

Estimation practices will be reviewed during
Sprint Retrospectives.

Improvements may be introduced based on:

- Estimation accuracy.
- Completed Sprint velocity.
- Unexpected implementation complexity.
- Testing difficulties.
- Architectural changes.
- Technical dependencies.
- Mathematical validation effort.
- Pedagogical validation effort.
- Development bottlenecks.
- Lessons learned during development.