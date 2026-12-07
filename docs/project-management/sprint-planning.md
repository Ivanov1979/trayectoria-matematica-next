# Sprint Planning

## 1. Purpose

This document establishes the Sprint Planning process
for Trayectoria Matemática.

Its purpose is to transform prioritized and refined
Product Backlog items into manageable development
increments that provide educational, technical,
operational, or user value.

Sprint Planning integrates requirements management,
relative estimation, development capacity, software
testing, and quality assurance.

## 2. Sprint Framework

The project adopts an iterative and incremental
development approach based on Scrum.

Each Sprint should produce a usable increment that
satisfies the applicable Definition of Done.

The initial proposed Sprint duration is two weeks.

Sprint duration should remain consistent unless
a justified process improvement requires a change.

## 3. Sprint Planning Objectives

Sprint Planning addresses three fundamental questions:

1. Why is this Sprint valuable?
2. What can be completed during this Sprint?
3. How will the selected work be completed?

The expected outputs are:

- A Sprint Goal.
- Selected Product Backlog items.
- An actionable implementation plan.
- Identified testing activities.
- Identified dependencies and risks.

Together, the Sprint Goal, selected Product Backlog
items, and delivery plan constitute the Sprint Backlog.

## 4. Sprint Planning Inputs

The following information supports Sprint Planning:

- Product Goal.
- Product Backlog.
- User Stories.
- Functional requirements.
- Acceptance criteria.
- Non-functional requirements.
- Definition of Ready.
- Definition of Done.
- Story Point estimates.
- Priority classifications.
- Technical dependencies.
- Available development capacity.
- Historical Sprint velocity when available.
- Previous Sprint results.
- Relevant stakeholder feedback.

## 5. Product Backlog Refinement

Product Backlog Refinement is an ongoing activity
that prepares requirements for future development.

Refinement should include:

- Reviewing User Stories.
- Clarifying functional requirements.
- Reviewing acceptance criteria.
- Identifying non-functional requirements.
- Identifying technical dependencies.
- Identifying mathematical requirements.
- Identifying pedagogical requirements.
- Identifying testing scenarios.
- Estimating development effort.
- Reviewing priority.
- Decomposing large User Stories.
- Evaluating the Definition of Ready.

Refinement should reduce uncertainty before
implementation begins.

Not every Product Backlog item needs to be fully
refined at the same time.

Requirements expected to be developed soon should
receive greater refinement attention.

## 6. Sprint Goal

Every development Sprint must have a Sprint Goal.

The Sprint Goal establishes the primary objective
and provides coherence to the selected work.

A Sprint Goal should be:

- Clear.
- Understandable.
- Achievable.
- Valuable.
- Consistent with the Product Goal.

The Sprint Goal should describe an intended outcome
rather than simply listing unrelated tasks.

Example:

Establish a reliable PostgreSQL persistence layer
that supports future authentication and curricular
management functionality.

This example is illustrative and does not represent
an approved Sprint Goal.

## 7. Development Capacity

Development capacity represents the availability
and effort that can reasonably be dedicated to
the Sprint.

Capacity planning should consider:

- Available development time.
- Teaching responsibilities.
- Professional commitments.
- Academic responsibilities.
- Holidays.
- Planned absences.
- Maintenance activities.
- Technical investigation.
- Testing and documentation effort.
- Unexpected development work.

Development capacity must be evaluated before
selecting User Stories.

The initial Sprints should use conservative
capacity assumptions because historical development
velocity is not yet established.

## 8. User Story Selection

User Stories should be selected according to:

- Alignment with the Sprint Goal.
- Educational value.
- User value.
- Technical dependencies.
- Priority.
- Development readiness.
- Story Point estimates.
- Available development capacity.
- Security requirements.
- Architectural requirements.
- Identified risks.

Selected User Stories should satisfy the applicable
Definition of Ready criteria.

User Stories must not be selected solely because
they have the highest priority or smallest estimate.

The selected work should contribute to a coherent
and achievable Sprint Goal.

## 9. Dependency Management

Dependencies must be evaluated before selecting
User Stories.

Dependencies may include:

- Architectural dependencies.
- Database dependencies.
- Authentication dependencies.
- Authorization dependencies.
- Curricular dependencies.
- Mathematical resource dependencies.
- External service dependencies.
- Testing environment dependencies.

Blocking dependencies must be resolved or addressed
through an explicit implementation plan.

Dependencies within the same Sprint may be accepted
when their implementation order is understood and
the Sprint Goal remains achievable.

Unresolved external dependencies should not be
ignored during Sprint Planning.

## 10. Sprint Backlog

The Sprint Backlog contains:

- The Sprint Goal.
- Selected User Stories.
- Development tasks.
- Testing tasks.
- Documentation tasks.
- Relevant technical investigations.
- An actionable delivery plan.

The Sprint Backlog is updated as additional
information becomes available during development.

It should remain transparent and reflect the
current state of the Sprint.

## 11. User Story Decomposition

Selected User Stories may be decomposed into
smaller implementation tasks.

Applicable tasks may include:

- Requirements clarification.
- Technical design.
- Database schema development.
- Database migration.
- Backend implementation.
- API development.
- Frontend implementation.
- Mathematical algorithm development.
- Interactive resource development.
- Unit testing.
- Integration testing.
- End-to-end testing.
- Security testing.
- Accessibility testing.
- Mathematical verification.
- Pedagogical validation.
- Documentation.
- Code review.
- Integration.

Tasks should have a clear purpose and remain
traceable to their corresponding User Story.

Story Points should not be double-counted between
a User Story and its implementation tasks.

## 12. Shift-Left Testing

Testing must be considered during Sprint Planning
rather than postponed until implementation ends.

For each selected User Story:

- Review acceptance criteria.
- Identify applicable testing categories.
- Identify positive scenarios.
- Identify negative scenarios.
- Identify boundary conditions.
- Identify required test data.
- Identify testing environment requirements.
- Identify mathematical validation requirements.
- Identify pedagogical validation requirements.
- Identify security and accessibility requirements.

Test scenarios should be prepared before or
alongside implementation when practical.

Testing effort must be included in the Sprint
capacity forecast.

## 13. Sprint Planning Procedure

The following procedure supports Sprint Planning:

1. Review the Product Goal.
2. Review the current Product Backlog.
3. Review previous Sprint results when available.
4. Review stakeholder feedback.
5. Determine available development capacity.
6. Propose the Sprint Goal.
7. Identify candidate User Stories.
8. Review priorities and dependencies.
9. Verify the Definition of Ready.
10. Review Story Point estimates.
11. Select a realistic amount of work.
12. Identify implementation tasks.
13. Identify testing and validation activities.
14. Identify risks and mitigation actions.
15. Confirm the Sprint Goal.
16. Configure the Sprint Backlog in GitHub Projects.

Sprint Planning should produce a realistic forecast,
not a guarantee that every selected User Story
will be completed.

## 14. GitHub Project Configuration

GitHub Projects supports Sprint Planning through
the following fields:

- Requirement ID.
- Item Type.
- Priority.
- Story Points.
- Sprint.
- Status.
- Test Status.

The Sprint Planning view should display selected
User Stories grouped by Sprint.

Before assigning a User Story to a Sprint:

- [ ] The Requirement ID is configured.
- [ ] The Item Type is User Story.
- [ ] The Priority is assigned.
- [ ] Story Points are estimated.
- [ ] Applicable Definition of Ready criteria are satisfied.
- [ ] Blocking dependencies are evaluated.
- [ ] The User Story contributes to the Sprint Goal.

Sprint assignment does not automatically indicate
that implementation has started.

## 15. Sprint Execution

During Sprint execution, selected User Stories
progress through the established project workflow:

Ready -> In Progress -> Testing -> Review -> Done

Transitions must follow the rules documented in
the project workflow.

The workflow is iterative rather than strictly
linear.

User Stories may return to previous states when
defects, incomplete requirements, or additional
implementation needs are identified.

Testing and documentation should occur throughout
development.

## 16. Daily Scrum

The Daily Scrum supports inspection of progress
toward the Sprint Goal and adaptation of the
Sprint Backlog.

The project should evaluate:

- Progress toward the Sprint Goal.
- Completed development activities.
- Current development activities.
- Upcoming development activities.
- Identified impediments.
- Testing results.
- Technical risks.

The Daily Scrum should remain focused on planning
the next day of development.

During individual development, a short daily
self-inspection may be used as an adaptation.

Individual self-inspection must not be represented
as a collaborative team meeting.

## 17. Sprint Scope Management

The Sprint Backlog may be adapted during the Sprint
as additional information becomes available.

Changes may result from:

- Newly discovered technical dependencies.
- Clarified requirements.
- Identified defects.
- Unexpected implementation complexity.
- Security concerns.
- Changes in available development capacity.

Changes must not endanger the Sprint Goal.

Scope changes should be evaluated and documented
when they significantly affect the Sprint forecast.

Quality requirements must not be reduced solely
to complete more User Stories.

## 18. Impediment and Risk Management

Identified impediments should be documented.

Relevant information includes:

- Description.
- Affected User Story.
- Impact on the Sprint Goal.
- Identified cause.
- Proposed mitigation.
- Resolution status.

Examples of impediments include:

- Database connectivity problems.
- External service failures.
- Missing requirements.
- Unresolved architectural decisions.
- Security vulnerabilities.
- Testing environment problems.
- Mathematical correctness problems.
- Pedagogical inconsistencies.

Blocking issues should receive appropriate attention
before additional dependent work begins.

## 19. Sprint Review

The Sprint Review evaluates the outcome of the
Sprint and considers future adaptations.

Activities may include:

- Reviewing the Sprint Goal.
- Demonstrating completed functionality.
- Reviewing the usable increment.
- Reviewing acceptance criteria.
- Reviewing testing evidence.
- Evaluating mathematical correctness.
- Evaluating pedagogical effectiveness.
- Gathering stakeholder feedback.
- Reviewing changes in project priorities.
- Adapting the Product Backlog.

Incomplete User Stories must not be presented
as completed functionality.

The Sprint Review is not a mandatory release gate.

## 20. Sprint Retrospective

The Sprint Retrospective identifies opportunities
to improve quality and development effectiveness.

The following questions may guide reflection:

- What worked well?
- What difficulties were encountered?
- What caused development delays?
- Were requirements sufficiently refined?
- Were estimates realistic?
- Were testing activities effective?
- Were mathematical requirements correctly implemented?
- Were pedagogical requirements correctly validated?
- What should be improved during the next Sprint?

Improvement actions should be specific, achievable,
and documented when appropriate.

## 21. Sprint Completion

A User Story is considered complete only when
all applicable Definition of Done criteria have
been satisfied.

Sprint completion does not automatically imply
that all selected User Stories are complete.

At the end of the Sprint:

- Review completed User Stories.
- Review incomplete User Stories.
- Review the Sprint Goal outcome.
- Record relevant testing evidence.
- Calculate completed Sprint velocity.
- Document unresolved defects.
- Review outstanding dependencies.
- Record improvement opportunities.

Only completed User Stories contribute to
completed Sprint velocity.

## 22. Incomplete User Stories

User Stories that do not satisfy the Definition
of Done must not be marked as Done.

Incomplete User Stories must be reconsidered
within the Product Backlog.

Their priority, scope, remaining effort, and
dependencies should be reviewed.

Incomplete User Stories must not automatically
be assigned to the next Sprint without evaluation.

Previously completed implementation and testing
evidence should be preserved.

Relevant tests must be repeated when changes
invalidate previous results.

## 23. Initial Project Foundation

Before regular feature development, the project
requires an initial foundation period.

This period is informally referred to as Sprint 0.

Sprint 0 is a project-specific preparation practice
and is not a formal Scrum event or required Sprint.

Foundation activities include:

- Establishing the Product Backlog.
- Configuring GitHub Projects.
- Documenting the development methodology.
- Documenting the project workflow.
- Establishing the Definition of Ready.
- Establishing the Definition of Done.
- Establishing the branching strategy.
- Establishing estimation guidelines.
- Establishing Sprint Planning procedures.
- Establishing requirements traceability.
- Preparing the Software Requirements Specification.
- Preparing the software architecture.
- Preparing UML diagrams.
- Preparing the database architecture.
- Establishing the software testing strategy.
- Refining initial development requirements.

Foundation activities should produce verifiable
deliverables.

Administrative and planning work must not be
misrepresented as completed product functionality.

## 24. Proposed Development Roadmap

The following roadmap represents an initial
development sequence.

### Phase 0: Project Foundation

- Project management.
- Requirements specification.
- Software architecture.
- Database design.
- Testing strategy.

### Phase 1: Architecture and Authentication

- Next.js configuration.
- PostgreSQL configuration.
- Prisma ORM.
- Development environments.
- Authentication.
- Authorization.

### Phase 2: User Interfaces and Course Management

- Teacher interface.
- Student interface.
- Course management.
- Student enrollment.

### Phase 3: Curricular Architecture

- Learning Objectives.
- Assessment indicators.
- Mathematical skills.
- Cognitive processes.
- Learning trajectories.

### Phase 4: Interactive Mathematical Resources

- Mathematical manipulatives.
- Interactive visual patterns.
- Bar models.
- Mathematical balance.
- Number lines.
- Fraction models.
- Geometry.
- Mathematical tables and graphs.

### Phase 5: Learning Activities

- Learning activity engine.
- Dynamic activity parameters.
- Progressive challenges.
- Learning feedback.
- Activity assignments.
- Learning evidence.

### Phase 6: Assessment Management

- Assessment construction.
- Curricular question bank.
- Digital assessments.
- Assessment specifications.
- Formative assessment.

### Phase 7: Learning Analytics

- Assessment results.
- Learning Objective achievement.
- Mathematical skill analysis.
- Cognitive process analysis.
- Individual learning progress.

### Phase 8: Pedagogical AI and Reinforcement

- Contextual hints.
- Analogous examples.
- Learning difficulty identification.
- Pedagogical recommendations.
- Personalized reinforcement guides.

### Phase 9: Advanced Functionality and Production

- Printed assessment workflows.
- QR answer sheet identification.
- Optical Mark Recognition.
- Production readiness.
- Operational monitoring.
- Backup and recovery.

This roadmap is provisional.

A development phase may require multiple Sprints.

Testing, security, accessibility, deployment
automation, and maintenance must be incorporated
throughout development rather than postponed
until the final phase.

## 25. Sprint Planning Template

### Sprint Identification

Sprint:

Start Date:

End Date:

### Sprint Goal

Describe the intended Sprint outcome.

### Development Capacity

Available development time:

Known commitments:

Historical velocity:

Forecasted Story Points:

### Selected User Stories

| Requirement ID | User Story | Priority | Story Points |
| --- | --- | --- | --- |
| | | | |

### Implementation Plan

Describe the development activities and their
expected implementation order.

### Testing Plan

Describe applicable testing and validation activities.

### Dependencies

Identify technical and functional dependencies.

### Risks

Identify risks and proposed mitigation actions.

### Expected Increment

Describe the usable increment expected at the
end of the Sprint.

### Sprint Results

Completed User Stories:

Incomplete User Stories:

Completed Story Points:

Sprint Goal outcome:

Testing evidence:

### Improvement Actions

Document relevant retrospective improvement actions.

## 26. Continuous Improvement

Sprint Planning practices will be evaluated
during Sprint Retrospectives.

Improvements may be introduced based on:

- Sprint Goal achievement.
- Estimation accuracy.
- Development capacity.
- Historical velocity.
- Requirements quality.
- Technical dependencies.
- Testing effectiveness.
- Mathematical correctness.
- Pedagogical validation.
- Stakeholder feedback.
- Development bottlenecks.
- Lessons learned during development.