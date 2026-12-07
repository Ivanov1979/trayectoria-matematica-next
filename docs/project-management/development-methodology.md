
# Development Methodology

## 1. Project Overview

**Project:** Trayectoria Matemática

Trayectoria Matemática is an interactive educational
platform designed to develop mathematical skills through
progressive learning trajectories aligned with curricular
learning objectives.

## 2. Development Approach

The project adopts an Agile development approach based on
Scrum, supported by Shift-Left Testing, DevOps practices,
Configuration Management, and Requirements Traceability.

The methodology promotes incremental development,
continuous improvement, early defect detection, and
pedagogical validation.

## 3. Scrum Framework

Scrum provides the framework for organizing and managing
software development.

### 3.1 Product Backlog

The Product Backlog contains the functional and technical
requirements of the platform.

The initial baseline consists of:

- 16 Epics.
- 126 User Stories.
- 142 unique requirement identifiers.

The Product Backlog is maintained in GitHub Projects.

### 3.2 Scrum Accountabilities

- Product Owner: Defines product requirements and priorities.
- Scrum Master: Facilitates Scrum practices and helps
  remove impediments.
- Developers: Design, implement, test, and maintain
  the software.

During individual development, these responsibilities
may be performed by the same person.

### 3.3 Sprints

Development is organized into iterative development cycles.

The initial proposed Sprint duration is two weeks.

Each Sprint should have:

- Sprint Goal.
- Sprint Backlog.
- Defined acceptance criteria.
- Testing activities.
- A usable Increment meeting the Definition of Done.

### 3.4 Scrum Events

- Sprint Planning.
- Daily Scrum.
- Sprint Review.
- Sprint Retrospective.

## 4. Shift-Left Testing

Testing activities begin during requirements analysis
rather than after implementation.

Each User Story should include:

- Functional requirements.
- Acceptance criteria.
- Relevant non-functional requirements.
- Test scenarios.
- Expected results.

Testing activities are incorporated throughout the
software development lifecycle.

## 5. Verification and Validation

### 5.1 Verification

Verification determines whether the software conforms
to its specified requirements.

Key activities include:

- Requirements reviews.
- Architecture reviews.
- Code reviews.
- Unit testing.
- Integration testing.
- System testing.

### 5.2 Validation

Validation determines whether the software satisfies
the actual needs of its intended users.

Key activities include:

- User Acceptance Testing.
- Teacher feedback.
- Student usability testing.
- Mathematical correctness validation.
- Pedagogical validation.
- Curricular alignment validation.

## 6. DevOps Practices

The project incorporates DevOps practices to improve
software delivery and operational reliability.

Planned practices include:

- Version control using Git and GitHub.
- Continuous Integration.
- Continuous Delivery.
- Automated testing.
- Automated deployment.
- Application monitoring.
- Preventive maintenance.

## 7. Configuration Management

All relevant software artifacts must be version-controlled.

These include:

- Source code.
- Technical documentation.
- Requirements.
- Database schemas.
- Database migrations.
- Test scripts.
- Automation scripts.

Sensitive credentials must not be committed to the
repository.

## 8. Requirements Traceability

Each requirement is identified using a unique identifier.

Examples:

- EP-01: System Architecture.
- US-01.01: Next.js Configuration.

Requirements should be traceable to:

- Parent Epic.
- Acceptance criteria.
- Implementation.
- Test cases.
- Test results.
- Pull requests.
- Defects.

## 9. Software Quality

Software quality is a continuous responsibility throughout
the development process.

The project considers:

- Functional correctness.
- Mathematical correctness.
- Pedagogical effectiveness.
- Security.
- Accessibility.
- Usability.
- Performance.
- Reliability.
- Maintainability.

## 10. Continuous Improvement

The development methodology will be reviewed and improved
through Sprint Retrospectives, testing results, user
feedback, and lessons learned during development.
