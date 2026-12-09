# Software Requirements Specification (SRS)

## Document Information

| Attribute | Description |
|---|---|
| Project | Trayectoria Matemática |
| Document | Software Requirements Specification |
| Version | 0.1.0 |
| Status | Draft |
| Author | Iván Sanhueza Antris |
| Development Methodology | Agile Scrum |
| Repository | trayectoria-matematica-next |
| Documentation Language | English |
| Platform Language | Spanish |

---

## 1. Introduction

Trayectoria Matemática is an educational software
platform designed to support the progressive
development of mathematical learning through
interactive activities, curricular alignment,
assessment, learning analytics, and personalized
pedagogical support.

The platform integrates educational methodologies
with software engineering principles to provide
a structured learning environment for teachers
and students.

Trayectoria Matemática is not simply a collection
of mathematical exercises.

It is a structured learning platform designed
to develop mathematical skills, cognitive
processes, and meaningful learning experiences
aligned with curricular learning objectives.

### 1.1 Document Purpose

This Software Requirements Specification (SRS)
defines the functional, non-functional,
mathematical, pedagogical, and operational
requirements of Trayectoria Matemática.

The document establishes a common reference for:

- Requirements analysis.
- System architecture.
- Software design.
- Database design.
- Software implementation.
- Software testing.
- Verification and validation.
- Requirements traceability.
- Deployment and maintenance.
- Requirements change management.

### 1.2 Intended Audience

This document is intended for:

- Product Owners.
- Software developers.
- Software architects.
- Database designers.
- Quality assurance engineers.
- Software testers.
- Mathematics teachers.
- Educational specialists.
- Project stakeholders.
- Future project contributors.

### 1.3 Related Documents

This specification must remain consistent with:

- Product Backlog.
- Development Methodology.
- Development Workflow.
- Definition of Ready.
- Definition of Done.
- Branching Strategy.
- Estimation Guidelines.
- Sprint Planning.
- Requirements Traceability.

These documents are maintained within the
project repository.

### 1.4 Document Evolution

The SRS is a controlled and evolving document.

Requirements may be refined throughout the
development lifecycle according to:

- Stakeholder feedback.
- Curricular requirements.
- Pedagogical validation.
- Technical discoveries.
- Software testing results.
- Security requirements.
- Changes in project scope.

Requirements changes must follow the established
change management and traceability procedures.

---

## 2. Purpose and Scope

### 2.1 Product Purpose

The purpose of Trayectoria Matemática is to
support mathematical learning through structured,
interactive, progressive, and personalized
educational experiences.

The platform aims to connect:

- Curricular learning objectives.
- Assessment indicators.
- Mathematical skills.
- Cognitive processes.
- Interactive learning activities.
- Assessment instruments.
- Learning evidence.
- Pedagogical decision-making.
- Personalized reinforcement.

### 2.2 General Objectives

The platform shall support the following objectives:

- Develop mathematical understanding.
- Promote mathematical skill development.
- Provide progressive learning experiences.
- Facilitate interactive mathematical exploration.
- Support teachers in educational planning.
- Facilitate assessment construction.
- Automate applicable assessment correction.
- Provide meaningful learning analytics.
- Identify individual learning difficulties.
- Support personalized reinforcement.
- Provide contextual pedagogical assistance.
- Improve evidence-based educational decisions.

### 2.3 Product Scope

The product scope is organized into sixteen
functional and technical domains.

| Epic ID | Domain |
|---|---|
| EP-01 | System Architecture |
| EP-02 | Authentication and Authorization |
| EP-03 | Curricular Architecture |
| EP-04 | Teacher Interface |
| EP-05 | Student Interface |
| EP-06 | Course Management |
| EP-07 | Interactive Mathematical Resources |
| EP-08 | Learning Activity Engine |
| EP-09 | Practicar para aprender |
| EP-10 | Assessment Management |
| EP-11 | Assessment Correction |
| EP-12 | Learning Analytics |
| EP-13 | Pedagogical AI |
| EP-14 | Personalized Reinforcement |
| EP-15 | Software Quality and Testing |
| EP-16 | Deployment and Maintenance |

Detailed requirements shall be traceable to
the corresponding Epics and User Stories.

### 2.4 Initial Requirements Baseline

The initial Product Backlog consists of:

- 16 Epics.
- 126 User Stories.

The Product Backlog establishes the initial
requirements foundation.

The existence of a User Story does not imply
that its requirements have been fully refined,
implemented, tested, or validated.

### 2.5 Scope Management

New requirements must be evaluated according to:

- Educational value.
- Stakeholder needs.
- Technical feasibility.
- Development effort.
- Security implications.
- Architectural impact.
- Testing requirements.
- Project priorities.

Approved changes must be reflected in the
appropriate project artifacts.

---

## 3. Product Overview

### 3.1 Product Vision

Trayectoria Matemática provides a structured
educational environment where students progressively
develop mathematical understanding through
interactive learning experiences.

Teachers use the platform to organize learning
activities, construct assessments, analyze
learning evidence, and make informed
pedagogical decisions.

### 3.2 Product Perspective

Trayectoria Matemática is a web-based educational
software platform.

The system integrates:

- User authentication.
- Role-based authorization.
- Curricular information.
- Course management.
- Interactive mathematical resources.
- Learning activities.
- Assessment management.
- Assessment correction.
- Learning analytics.
- Artificial intelligence assistance.
- Personalized reinforcement.

These capabilities operate within an integrated
software environment.

### 3.3 Educational Foundation

The platform incorporates educational principles
related to:

- Curricular alignment.
- Progressive learning trajectories.
- Mathematical skill development.
- Concrete, pictorial, and symbolic representations.
- Cognitive process development.
- Formative assessment.
- Evidence-based pedagogical decisions.
- Personalized learning support.

Educational requirements must be validated
in addition to technical implementation.

### 3.4 Mathematical Skills

The platform recognizes four mathematical skills:

| Mathematical Skill |
|---|
| Representar |
| Modelar |
| Resolver problemas |
| Argumentar y comunicar |

Mathematical skills constitute a fundamental
classification dimension within the platform.

Applicable learning activities and assessment
questions shall be associated with the
mathematical skills they develop or assess.

### 3.5 Cognitive Processes

Trayectoria Matemática uses an adapted
classification based on Bloom's revised taxonomy.

The platform recognizes five cognitive processes:

| Cognitive Process |
|---|
| Comprender |
| Aplicar |
| Analizar |
| Evaluar |
| Crear |

Although Recordar belongs to Bloom's revised
taxonomy, it is not included as a separate
cognitive classification within the platform.

Cognitive classification must reflect the
actual cognitive demand of an activity.

Classification must not depend exclusively
on the verb used in an instruction.

Mathematical skills and cognitive processes
represent separate classification dimensions.

### 3.6 Learning Trajectories

Learning trajectories organize educational
experiences into progressive sequences.

A learning trajectory may incorporate:

- Learning objectives.
- Assessment indicators.
- Mathematical concepts.
- Mathematical skills.
- Cognitive processes.
- Interactive resources.
- Learning activities.
- Learning evidence.
- Reinforcement activities.

Learning progression must not be determined
exclusively by activity completion.

Activity completion and demonstrated learning
achievement represent different concepts.

### 3.7 Learning Activities

Learning activities are designed to develop
mathematical understanding and skills.

Students may interact with:

- Mathematical manipulatives.
- Visual patterns.
- Drag-and-drop interactions.
- Mathematical diagrams.
- Mathematical balances.
- Number lines.
- Fraction representations.
- Geometric representations.
- Mathematical tables.
- Dynamic graphs.
- Mathematical expressions.
- Probability simulations.
- Input-output machines.
- Interactive mathematical explanations.

Learning activities shall provide opportunities
for exploration, practice, feedback, and
progressive improvement.

Learning activities shall not directly generate
formal academic grades.

Students shall have opportunities to retry
learning activities and receive appropriate
pedagogical assistance.

Learning evidence shall support the identification
of difficulties and personalized reinforcement.

### 3.8 Assessment

The platform shall support:

- Diagnostic assessment.
- Formative assessment.
- Summative assessment.

Assessment instruments may incorporate digital
and printed application modalities.

Assessment results shall be associated with
the corresponding curricular and pedagogical
classification dimensions.

Practice evidence and formal assessment evidence
must remain distinguishable.

Assessment construction shall support alignment
with learning objectives, assessment indicators,
mathematical skills, and cognitive processes.

### 3.9 Learning Analytics

Learning analytics shall support the analysis of:

- Learning objective achievement.
- Mathematical skill development.
- Cognitive process development.
- Individual student performance.
- Course-level performance.
- Learning evolution.
- Learning difficulties.
- Reinforcement needs.

Learning analytics must distinguish missing
evidence from demonstrated low achievement.

The absence of learning evidence must not
automatically be interpreted as zero achievement.

### 3.10 Pedagogical Artificial Intelligence

Artificial intelligence shall support
educational processes through:

- Contextual hints.
- Mathematical guidance.
- Analogous mathematical examples.
- Assessment construction assistance.
- Identification of learning difficulties.
- Pedagogical recommendations.

Artificial intelligence shall support rather
than replace professional pedagogical judgment.

AI-generated educational recommendations and
assessment content must be subject to appropriate
validation.

Pedagogical assistance during learning activities
shall guide students toward understanding
without directly revealing the expected answer.

### 3.11 Personalized Reinforcement

The platform shall support personalized
reinforcement based on individual learning evidence.

Reinforcement may include:

- Identification of unsuccessful learning activities.
- Identification of incomplete learning activities.
- Additional mathematical practice.
- Personalized reinforcement guides.
- Printable reinforcement guides.
- Teacher review of learning difficulties.
- Assignment of additional learning activities.

Reinforcement shall support the progressive
development of mathematical understanding.

---

## 4. Stakeholders

### 4.1 Students

Students are the primary beneficiaries of
the educational platform.

Their principal needs include:

- Accessible learning experiences.
- Clear mathematical explanations.
- Interactive learning activities.
- Immediate learning feedback.
- Opportunities to retry activities.
- Personalized learning support.
- Access to individual learning progress.
- Appropriate reinforcement activities.

### 4.2 Mathematics Teachers

Teachers are responsible for organizing,
supporting, and evaluating mathematical learning.

Their principal needs include:

- Course management.
- Student management.
- Curricular organization.
- Learning activity assignment.
- Assessment construction.
- Assessment application.
- Assessment correction.
- Learning evidence analysis.
- Identification of learning difficulties.
- Personalized reinforcement.

### 4.3 Educational Institutions

Educational institutions are stakeholders
interested in the appropriate use of educational
technology.

Their interests may include:

- Educational quality.
- Curricular alignment.
- Student data protection.
- Reliable educational information.
- Accessibility.
- Platform availability.

Institutional stakeholder status does not
automatically establish an institutional
administration role within the software.

### 4.4 Product Owner

The Product Owner is accountable for maximizing
the value of the product.

Responsibilities include:

- Establishing the product vision.
- Managing Product Backlog priorities.
- Clarifying stakeholder needs.
- Evaluating proposed requirements.
- Supporting product decisions.
- Maintaining alignment with educational goals.

### 4.5 Scrum Master

The Scrum Master is accountable for establishing
Scrum and supporting its effective application.

Responsibilities include:

- Supporting Scrum practices.
- Facilitating continuous improvement.
- Supporting the identification and removal
  of impediments.
- Promoting effective collaboration.
- Supporting productive Scrum events.

The application of Scrum accountabilities
must reflect the current project organization.

### 4.6 Development Team

The developers are responsible for creating
and maintaining the software product.

Responsibilities include:

- Requirements analysis.
- Software architecture.
- Software design.
- Database design.
- Software implementation.
- Software testing.
- Technical documentation.
- Security implementation.
- Deployment and maintenance.

### 4.7 Quality Assurance

Quality assurance responsibilities include:

- Requirements verification.
- Test design.
- Test execution.
- Defect identification.
- Regression testing.
- Requirements traceability.
- Mathematical correctness verification.
- Pedagogical validation support.
- Software quality evaluation.

Quality assurance activities shall be integrated
throughout the development lifecycle.

Quality assurance is a shared responsibility
and must not be restricted to a final
development phase.

### 4.8 Stakeholder Communication

Stakeholder communication shall support:

- Requirements identification.
- Requirements clarification.
- Feedback collection.
- Requirements validation.
- Product demonstrations.
- Educational validation.
- Continuous improvement.

Stakeholder feedback must be evaluated before
being incorporated into the requirements baseline.

---

## 5. User Classes and Characteristics

### 5.1 Teacher

Teachers are authenticated users responsible
for managing educational processes.

Teacher capabilities include:

- Managing mathematics courses.
- Managing course enrollment.
- Selecting learning objectives.
- Previewing learning activities.
- Assigning learning activities.
- Creating assessments.
- Applying assessments.
- Reviewing assessment correction.
- Analyzing learning evidence.
- Reviewing pedagogical recommendations.
- Managing reinforcement activities.
- Managing personal account configuration.

Teacher permissions must be restricted to
authorized educational resources and data.

### 5.2 Student

Students are authenticated users participating
in educational activities.

Student capabilities include:

- Accessing assigned learning activities.
- Interacting with mathematical resources.
- Receiving learning feedback.
- Retrying learning activities.
- Accessing assigned assessments.
- Completing digital assessments.
- Reviewing authorized assessment results.
- Reviewing individual learning progress.
- Accessing personalized reinforcement.
- Receiving contextual pedagogical assistance.

Students must not access the private learning
information of other students.

### 5.3 Technical Maintenance Personnel

Technical maintenance personnel are responsible
for maintaining the software infrastructure.

Their responsibilities may include:

- Application maintenance.
- Database maintenance.
- Security monitoring.
- System configuration.
- Backup and recovery.
- Deployment management.
- Performance monitoring.
- Defect resolution.

Technical maintenance responsibilities do not
automatically grant unrestricted access to
student information.

Specific administrative permissions must be
defined and validated before implementation.

### 5.4 User Characteristics

The platform must consider differences in:

- User age.
- Mathematical knowledge.
- Digital literacy.
- Educational experience.
- Accessibility needs.
- Device capabilities.
- Internet connectivity.

User interfaces must be appropriate for the
intended educational audience.

### 5.5 Authorization Principles

Access to protected resources must follow
role-based authorization principles.

Authorization must consider:

- User identity.
- User role.
- Resource ownership.
- Course membership.
- Activity assignment.
- Assessment assignment.
- Data access permissions.

Authentication alone must not be considered
sufficient authorization to access protected
resources.

Authorization must be enforced on the server
for protected operations.

### 5.6 User Access Boundaries

Teachers and students shall have different
navigation systems and authorized capabilities.

Students shall not access teacher-only
administrative or pedagogical management tools.

Teachers shall not access courses or student
information for which they lack authorization.

The visibility of an interface element must
not be considered a security control.

Protected operations must remain secured
even when accessed directly through an API.

---

## 6. Operating Environment

### 6.1 Application Environment

Trayectoria Matemática is designed as a
web-based educational application.

Users shall access the platform through
supported web browsers.

The application shall support appropriate
interaction across:

- Desktop computers.
- Laptop computers.
- Tablets.
- Compatible mobile devices.

Detailed browser and device compatibility
requirements shall be defined during
requirements refinement.

### 6.2 Development Technology

The current technical direction incorporates:

| Technology | Purpose |
|---|---|
| Next.js | Web application framework |
| React | User interface development |
| TypeScript | Application development |
| PostgreSQL | Relational database |
| Prisma ORM | Database access and schema management |
| Auth.js | Authentication |
| Git | Version control |
| GitHub | Source code repository |
| GitHub Projects | Project management |

The technical direction shall be reviewed
during system architecture development.

The existing application uses MongoDB.

Migration to PostgreSQL must be planned,
implemented, verified, and validated before
the relational database architecture can
be considered operational.

### 6.3 Development Environments

The project shall distinguish between:

- Local development environment.
- Testing environment.
- Staging or preview environment.
- Production environment.

Environment-specific configuration must be
managed independently of application source code.

Sensitive configuration values must not be
committed to the source code repository.

Production student information must not be
used in development or testing environments
without appropriate authorization and safeguards.

Synthetic test data should be preferred
for development and software testing.

### 6.4 Deployment Environment

The deployment environment must support:

- Secure application hosting.
- Database connectivity.
- HTTPS communication.
- Environment configuration.
- Application monitoring.
- Database backup and recovery.
- Controlled software deployment.
- Appropriate scalability.

The final production infrastructure shall
be established during architecture and
deployment planning.

### 6.5 Network Requirements

The platform requires network connectivity
for server-dependent operations.

Network-dependent operations may include:

- Authentication.
- Course management.
- Activity assignment.
- Learning progress synchronization.
- Assessment submission.
- Learning analytics.
- Artificial intelligence services.

The application must provide appropriate
feedback when network-dependent operations
cannot be completed.

Offline functionality is not established
as an initial requirement.

### 6.6 Language Requirements

The primary user interface language shall
be Spanish.

Technical documentation and software
engineering artifacts shall be maintained
in English.

Mathematical and curricular terminology
must remain consistent with the educational
context of the platform.

Additional interface languages may be
considered through future requirements
refinement.

## 7. Functional Requirements

Functional requirements define the capabilities
and observable behaviors that Trayectoria
Matemática must provide.

Functional requirements shall be derived from
stakeholder needs, educational requirements,
and the established Product Backlog.

Each functional requirement must be traceable
to its originating User Story.

### 7.1 Requirements Identification
#### 7.1.1 Requirement Identification Convention

Functional requirements shall use the following
identification convention:

FR-US-XX.XX-NNN

Where:

- FR identifies a functional requirement.
- US identifies the originating User Story.
- XX.XX identifies the Epic and User Story.
- NNN identifies the individual requirement.

Example:

FR-US-02.01-001

This identifier represents the first functional
requirement associated with User Story US-02.01.

Requirement identifiers must remain unique
throughout the project lifecycle.

#### 7.1.2 Requirement Specification

Each functional requirement should establish:

- Unique requirement identifier.
- Originating User Story.
- Requirement title.
- Requirement description.
- Expected system behavior.
- Applicable business rules.
- Acceptance criteria references.
- Verification method.
- Relevant dependencies.

Additional information may be incorporated
when required to clarify system behavior.

#### 7.1.3 Requirement Quality

Functional requirements must be:

- Necessary.
- Clear.
- Unambiguous.
- Consistent.
- Feasible.
- Verifiable.
- Traceable.
- Appropriately scoped.

Requirements should describe observable
system behavior without unnecessarily
restricting implementation decisions.

Approved architectural constraints shall
be documented separately.

#### 7.1.4 Requirement Language

The following terminology shall be used:

- Shall: mandatory requirement.
- Should: recommended behavior.
- May: permitted or optional behavior.

Mandatory requirements must be supported
by appropriate acceptance criteria and
verification evidence.

#### 7.1.5 Requirements Traceability

Each applicable functional requirement shall
be traceable to:

- Originating Epic.
- Originating User Story.
- Acceptance criteria.
- Architectural components.
- Database components.
- Implementation artifacts.
- Test cases.
- Verification evidence.

Traceability shall follow the conventions
established in the Requirements Traceability
document.

#### 7.1.6 Acceptance Criteria

Acceptance criteria define the conditions
that must be satisfied for a requirement
or User Story to be accepted.

Acceptance criteria shall be identifiable,
observable, and verifiable.

Acceptance criteria may use the following
structure:

- Given: initial conditions.
- When: user action or system event.
- Then: expected system behavior.

Acceptance criteria must consider applicable
normal, alternative, boundary, and error
scenarios.

#### 7.1.7 Verification Methods

Requirements may be verified through:

- Document inspection.
- Code inspection.
- Unit testing.
- Integration testing.
- API testing.
- Database testing.
- End-to-end testing.
- Security testing.
- Accessibility testing.
- Performance testing.
- Load testing.
- Stress testing.
- Mathematical correctness verification.
- Pedagogical validation.
- User acceptance testing.

Verification methods shall be selected
according to the nature and risk of each
requirement.

#### 7.1.8 Requirements Refinement

The initial Product Backlog contains sixteen
Epics and 126 User Stories.

Detailed functional requirements shall be
developed and refined progressively.

Requirements refinement shall consider:

- Stakeholder needs.
- Educational value.
- Mathematical correctness.
- Curricular alignment.
- Technical feasibility.
- Security implications.
- Dependencies.
- Acceptance criteria.
- Verification methods.

The existence of a requirement does not
imply that the requirement has been
implemented or verified.

Requirements must satisfy the applicable
Definition of Ready before being selected
for implementation.

#### 7.1.9 Requirements Classification

The SRS shall distinguish between:

- Functional requirements.
- Non-functional requirements.
- Architectural constraints.
- Data requirements.
- Mathematical requirements.
- Pedagogical requirements.
- Operational requirements.
- Business rules.

A User Story may originate multiple
requirements belonging to different
classification categories.

Technical Epics must not be artificially
classified as functional requirements when
their requirements are architectural,
operational, or quality-related.

Cross-references shall be maintained
between related requirements.

#### 7.1.10 Requirements Change Control

Requirements changes must be evaluated
before being incorporated into the
controlled requirements baseline.

Change impact analysis shall consider:

- Related User Stories.
- Acceptance criteria.
- System architecture.
- Database design.
- Existing implementation.
- Test cases.
- Verification evidence.
- Mathematical correctness.
- Pedagogical consistency.
- Development effort.
- Project priorities.

Approved changes shall be documented
and reflected in the corresponding
project artifacts.

### 7.2 System Architecture Requirements

**Epic:** EP-01 — System Architecture

The system architecture establishes the technical
foundation required for the development, operation,
maintenance, and evolution of Trayectoria Matemática.

The architecture shall support the implementation
of an interactive mathematical learning platform
through maintainable software components and
appropriate development technologies.

This section consolidates the technical requirements
associated with EP-01.

Architectural constraints, non-functional requirements,
data requirements, and operational requirements
shall be cross-referenced in the corresponding
sections of this specification.

Detailed acceptance criteria, technical tasks,
and test cases shall remain traceable to their
originating User Stories.

#### 7.2.1 Next.js Configuration

**User Story:** US-01.01

**Source:** [US-01.01](../backlog/EP-01/US-01.01.md)

##### Purpose

Establish a Next.js and TypeScript development
environment that supports the construction of
a scalable, maintainable, and interactive
mathematical learning platform.

##### Architectural Requirements

- Next.js shall be installed and configured.

- TypeScript shall be configured correctly.

- React shall be available for user interface
  development.

- Tailwind CSS shall be available for application
  styling.

##### Operational Requirements

- The application shall execute successfully
  in the local development environment.

- The production build shall complete successfully.

##### Code Quality Requirements

- ESLint shall report no errors.

- TypeScript shall report no compilation errors.

##### Security Requirements

- Sensitive environment variables shall be
  protected from Git version control.

- Repository configuration shall be reviewed
  to prevent the accidental inclusion of
  sensitive environment files.

##### Documentation Requirements

The development environment shall be documented.

Development documentation shall support:

- Installation and configuration.

- Node.js and npm compatibility.

- Local application execution.

- Production build execution.

- Code quality verification.

- Environment configuration.

The README.md document shall be updated
as required by the originating User Story.

##### Technical Verification

Technical verification shall include:

- Review of package.json.

- Verification of Node.js and npm compatibility.

- Inspection of the existing project structure.

- Execution of the development server.

- Execution of the production build.

- Review of .gitignore.

- Review of development documentation.

##### Test Case Traceability

| Test Case ID | Command | Expected Result |
|---|---|---|
| TC-01.01-01 | npm run dev | Application starts |
| TC-01.01-02 | npm run build | Build succeeds |
| TC-01.01-03 | npm run lint | No lint errors |
| TC-01.01-04 | npx tsc --noEmit | No TypeScript errors |

Existing Test Case identifiers shall be preserved.

Additional verification methods may be established
during test design to cover acceptance criteria
not addressed by the existing command-based tests.

##### Completion Criteria

US-01.01 shall satisfy the following conditions:

- All acceptance criteria are satisfied.

- All required test cases have passed.

- Development documentation has been updated.

- Code review has been completed.

- Applicable project Definition of Done
  requirements have been satisfied.

##### Requirements Status

The requirements described in this subsection
are derived from the existing Product Backlog.

Implementation status and verification results
shall be maintained in the corresponding
project management and testing artifacts.

#### 7.2.2 PostgreSQL Database

**User Story:** US-01.02

**Source:** [US-01.02](../backlog/EP-01/US-01.02.md)

##### Purpose

Establish a relational database that enables
Trayectoria Matemática to store, retrieve,
and manage educational information securely,
efficiently, and reliably.

##### Business Value

The relational database shall support the
relationships between:

- Teachers.
- Students.
- Courses.
- Curricular objectives.
- Interactive activities.
- Assessments.
- Learning evidence.

The database architecture shall support
the educational processes established
within the platform.

##### Architectural Requirements

- PostgreSQL shall be configured and accessible
  from the appropriate application environment.

- The application shall support connectivity
  to the PostgreSQL database.

- Development and production databases shall
  remain separated.

- Database connection pooling shall be configured.

- Database naming conventions shall be defined
  and documented.

##### Operational Requirements

- The application shall establish a database
  connection using valid configuration.

- The database shall support the execution
  of valid database queries.

- Database connections shall be managed
  efficiently.

- The database health endpoint shall be
  updated to verify PostgreSQL connectivity.

- Database connection failures shall be
  handled through controlled error responses.

##### Data Integrity Requirements

- Database entities shall use primary keys
  to establish unique record identification.

- Foreign keys shall enforce referential
  integrity between applicable relational
  entities.

- Unique constraints shall prevent duplicate
  values where uniqueness is required.

- Database operations that violate applicable
  integrity constraints shall be rejected.

The detailed relational data model shall
be established through the Entity Relationship
Diagram and database design documentation.

##### Security Requirements

- Database credentials shall be stored
  securely using environment variables.

- The DATABASE_URL environment variable
  shall support database connection
  configuration.

- Database credentials shall not be committed
  to the Git repository.

- Database connections using invalid
  credentials shall be rejected.

- Database security shall be verified
  before the User Story is considered complete.

##### Performance and Reliability Requirements

Database connection management shall support
efficient and reliable application operation.

Connection pooling shall be configured
according to the requirements and limitations
of the selected database infrastructure.

Concurrent database connections shall be
managed correctly.

Database unavailability shall not result
in uncontrolled application failures.

Detailed performance thresholds and
concurrency requirements shall be established
during non-functional requirements refinement.

##### Development Environment Requirements

A PostgreSQL development database shall
be established.

Development database configuration shall
remain distinguishable from production
database configuration.

The PostgreSQL hosting provider shall
be selected during architecture and
infrastructure planning.

##### Documentation Requirements

Database configuration shall be documented.

Database documentation shall address:

- Database hosting configuration.
- Development database configuration.
- Environment variable configuration.
- Database naming conventions.
- Entity Relationship Diagram.
- Connection pooling configuration.
- Database health verification.
- Database connection testing.
- Database security configuration.

##### Technical Verification

Technical verification shall include:

- Database configuration inspection.
- Database connectivity testing.
- Invalid credential testing.
- Database unavailability testing.
- Database query execution.
- Unique constraint verification.
- Foreign key constraint verification.
- Concurrent connection testing.
- Git configuration inspection.
- Database documentation review.

##### Test Case Traceability

| Test Case ID | Scenario | Expected Result |
|---|---|---|
| TC-01.02-01 | Valid database credentials | Connection successful |
| TC-01.02-02 | Invalid credentials | Connection rejected |
| TC-01.02-03 | Database unavailable | Controlled error response |
| TC-01.02-04 | Execute SELECT 1 | Query successful |
| TC-01.02-05 | Insert duplicate unique value | Operation rejected |
| TC-01.02-06 | Invalid foreign key | Operation rejected |
| TC-01.02-07 | Concurrent connections | Connections managed correctly |
| TC-01.02-08 | Review Git configuration | Credentials are not exposed |

Existing Test Case identifiers shall
be preserved.

Additional verification procedures shall
be defined when necessary to establish
complete acceptance criteria coverage.

##### Dependencies

| User Story | Dependency |
|---|---|
| US-01.01 | Next.js Configuration |

##### Related User Stories

| User Story | Description |
|---|---|
| US-01.03 | Prisma ORM |
| US-01.05 | Development Environments |
| US-01.06 | Database Migration |

##### Completion Criteria

US-01.02 shall satisfy the following conditions:

- All acceptance criteria are satisfied.

- All associated test cases have passed.

- Database security has been verified.

- Database architecture has been documented.

- Code review has been completed.

- Applicable project Definition of Done
  requirements have been satisfied.

##### Requirements Status

The requirements described in this subsection
are derived from the existing Product Backlog.

Database implementation, configuration,
security verification, and test execution
results shall be maintained in the
corresponding project artifacts.

#### 7.2.3 Prisma ORM

**User Story:** US-01.03

**Source:** [US-01.03](../backlog/EP-01/US-01.03.md)

##### Purpose

Integrate Prisma ORM with PostgreSQL to establish
a type-safe, maintainable, and scalable data
access layer for Trayectoria Matemática.

##### Business Value

The data access layer shall support efficient
management of educational information while
maintaining data integrity and reducing
database-related development errors.

##### Architectural Requirements

- Prisma ORM shall be installed and configured.

- Prisma shall support connectivity to the
  PostgreSQL database.

- Prisma Client shall be generated successfully.

- A reusable Prisma Client shall be configured.

- The data access layer shall support type-safe
  database operations.

- Prisma configuration shall remain consistent
  with the application architecture.

##### Database Schema Requirements

The initial database schema shall be defined
using Prisma.

The initial schema shall incorporate:

- A User model.

- Teacher and student roles.

- Applicable data types.

- Applicable primary keys.

- Applicable unique constraints.

- Applicable relational constraints.

The database schema shall support relationships
between educational entities.

Detailed entity definitions, attributes,
relationships, and cardinalities shall be
established during database design.

The Prisma schema shall remain consistent
with the approved relational data model.

##### Database Migration Requirements

Database schema changes shall be managed
through version-controlled migrations.

Migration management shall support:

- Creation of the initial database migration.

- Application of the initial migration.

- Review of database schema changes.

- Version control of migration artifacts.

- Documentation of migration procedures.

Migration artifacts shall remain traceable
to the corresponding database schema changes.

Database schema migrations must be distinguished
from the migration of existing application data
from MongoDB to PostgreSQL.

Existing application data migration is addressed
by US-01.06.

##### Functional Requirements

The data access layer shall support applicable
Create, Read, Update, and Delete operations.

Database operations shall support:

- Creation of valid records.

- Retrieval of existing records.

- Modification of authorized records.

- Removal of records when permitted.

- Management of relationships between entities.

Database operations must remain subject to
applicable authorization, data integrity,
and business rules.

Successful deletion of a test record does not
establish unrestricted deletion permissions
for production educational information.

##### Data Integrity Requirements

The data access layer shall maintain consistency
with PostgreSQL integrity constraints.

Database operations shall reject:

- Duplicate values where uniqueness is required.

- Invalid relationships between entities.

- Operations that violate applicable
  database constraints.

Duplicate user email addresses shall be
rejected according to the applicable user
identification requirements.

##### Security Requirements

- Database credentials shall be protected.

- Sensitive database configuration shall
  remain outside source code version control.

- Prisma shall use the authorized database
  connection configuration.

- Database operations shall remain subject
  to applicable server-side authorization.

##### Error Handling Requirements

Database errors shall be handled through
controlled application behavior.

Error handling shall consider:

- Database connection failures.

- Database unavailability.

- Unique constraint violations.

- Invalid relational operations.

- Other applicable database operation failures.

Database error responses shall not expose
sensitive configuration or credentials.

Detailed error handling behavior shall be
established during application and API design.

##### Code Quality Requirements

The Prisma integration shall support successful
TypeScript compilation.

Database access components shall remain
consistent with the established project
architecture and code quality requirements.

##### Documentation Requirements

Prisma configuration shall be documented.

Documentation shall address:

- Prisma installation and configuration.

- PostgreSQL connectivity.

- Prisma schema organization.

- Prisma Client generation.

- Reusable Prisma Client configuration.

- Database migration procedures.

- Database integration testing.

- Applicable database security configuration.

##### Technical Verification

Technical verification shall include:

- Prisma configuration inspection.

- Prisma schema validation.

- Prisma Client generation.

- Initial database migration execution.

- Database integration testing.

- CRUD operation verification.

- Unique constraint verification.

- Relationship constraint verification.

- Database error handling verification.

- Database credential protection review.

- TypeScript compilation verification.

- Migration documentation review.

##### Test Case Traceability

| Test Case ID | Scenario | Expected Result |
|---|---|---|
| TC-01.03-01 | Validate Prisma schema | Schema is valid |
| TC-01.03-02 | Generate Prisma Client | Client generated |
| TC-01.03-03 | Apply initial migration | Tables created |
| TC-01.03-04 | Create a user | Record persisted |
| TC-01.03-05 | Retrieve a user | Correct record returned |
| TC-01.03-06 | Update a user | Record updated |
| TC-01.03-07 | Delete a test user | Record removed |
| TC-01.03-08 | Duplicate email | Operation rejected |
| TC-01.03-09 | Invalid relationship | Operation rejected |
| TC-01.03-10 | Database unavailable | Controlled error |

Existing Test Case identifiers shall be
preserved.

Database integration tests shall use an
appropriate testing environment.

Synthetic test records should be preferred
over production educational information.

Additional verification procedures shall
be established when necessary to achieve
complete acceptance criteria coverage.

##### Dependencies

| User Story | Dependency |
|---|---|
| US-01.01 | Next.js Configuration |
| US-01.02 | PostgreSQL Database |

##### Completion Criteria

US-01.03 shall satisfy the following conditions:

- All acceptance criteria are satisfied.

- All associated test cases have passed.

- Database migrations have been reviewed.

- TypeScript compilation is successful.

- Documentation has been updated.

- Code review has been completed.

- Applicable project Definition of Done
  requirements have been satisfied.

##### Requirements Status

The requirements described in this subsection
are derived from the existing Product Backlog.

Prisma implementation, database schema design,
migration execution, and verification results
shall be maintained in the corresponding
project artifacts.

#### 7.2.4 Modular Architecture

**User Story:** US-01.04

**Source:** [US-01.04](../backlog/EP-01/US-01.04.md)

##### Purpose

Establish a modular software architecture that
supports the progressive development of
Trayectoria Matemática through reusable,
maintainable, and independently testable
software components.

##### Business Value

The modular architecture shall support:

- Reduction of code duplication.

- Reduction of development effort.

- Reusability of mathematical resources.

- Maintainability of software components.

- Independent verification of software modules.

- Progressive incorporation of interactive
  mathematical activities.

- Support for different curricular learning
  objectives.

##### Architectural Principles

The software architecture shall incorporate
the following principles:

- Separation of concerns.

- High cohesion.

- Low coupling.

- Component reusability.

- Maintainability.

- Extensibility.

- Independent testability.

- Clear module responsibilities.

Module boundaries and interfaces shall be
established during system architecture design.

##### Separation of Architectural Layers

The architecture shall distinguish between:

- Presentation layer.

- Application and business logic layer.

- Data access layer.

Presentation components shall not directly
assume database access responsibilities.

Business logic shall remain distinguishable
from user interface rendering.

Data access operations shall be organized
through the established data access layer.

##### Teacher and Student Interfaces

Teacher and student interfaces shall be
organized independently according to their
respective responsibilities.

The architecture shall support:

- Teacher-specific routes.

- Student-specific routes.

- Teacher-specific navigation.

- Student-specific navigation.

- Reusable shared interface components.

- Applicable server-side authorization.

Interface separation shall not replace
server-side authorization controls.

##### Reusable Mathematical Resources

Interactive mathematical resources shall be
designed as reusable software components.

The same mathematical resource shall support
multiple learning activities when appropriate.

Mathematical resource components shall not
be unnecessarily restricted to a single
curricular learning objective.

The architecture shall support the progressive
development of a reusable mathematical
component library.

##### Interactive Resource Architecture

The architecture shall support the following
interactive mathematical resource categories:

1. Visual mathematical patterns.

2. Interactive mathematical manipulatives.

3. Drag-and-drop interactions.

4. Bar models.

5. Interactive balances.

6. Number lines.

7. Fraction models.

8. Dynamic geometry.

9. Three-dimensional geometry.

10. Interactive tables.

11. Input-output mathematical machines.

12. Dynamic graphs.

13. Probability simulations.

14. Mathematical expression editors.

15. Visual answer alternatives.

16. Animated mathematical explanations.

Detailed functional and pedagogical requirements
for these resources shall remain traceable
to EP-07 — Interactive Mathematical Resources.

##### Activity Configuration Requirements

Activity configurations shall remain separate
from rendering logic.

The architecture shall support the modification
of mathematical activity parameters without
requiring unnecessary duplication of visual
components.

Applicable activity configurations may include:

- Mathematical parameters.

- Instructions.

- Interactive resource references.

- Expected mathematical relationships.

- Validation rules or validation references.

- Feedback configuration.

- Progression configuration.

Detailed activity configuration structures
shall be established during system and
data architecture design.

##### Mathematical Validation Requirements

Mathematical validation shall remain independent
of user interface rendering.

The architecture shall support mathematical
answer validation without requiring direct
interaction with visual components.

Mathematical validation shall support
independent software testing.

Mathematical correctness shall not depend
exclusively on artificial intelligence services.

Detailed mathematical validation requirements
shall be established in the corresponding
mathematical and pedagogical requirements.

##### Curricular Architecture Requirements

Curricular information shall remain separate
from learning activity execution.

The architecture shall distinguish between:

- Curricular learning objectives.

- Assessment indicators.

- Mathematical skills.

- Cognitive processes.

- Mathematical resource definitions.

- Learning activity configurations.

- Learning activity execution.

Curricular information shall support the
organization and classification of educational
activities without being unnecessarily coupled
to their rendering or execution logic.

##### Learning Activity Engine

The architecture shall support an independent
learning activity engine.

The learning activity engine shall support
the execution of interactive mathematical
activities using applicable mathematical
resources and activity configurations.

Detailed learning activity engine requirements
shall remain traceable to EP-08.

##### Assessment Engine

The architecture shall support an assessment
engine that remains independent of the
learning activity engine.

The separation shall support distinct
educational purposes, execution rules,
and evidence management requirements.

Learning activities shall not automatically
generate formal academic grades.

Assessment operations shall follow the
applicable assessment requirements and
business rules.

Shared mathematical resources may be reused
by both engines when appropriate.

##### Learning Evidence Service

The architecture shall support a learning
evidence service.

The service shall support the management
of educational evidence generated through
applicable platform operations.

Learning activity evidence and formal
assessment evidence shall remain distinguishable.

Detailed evidence requirements shall be
established in the corresponding learning
activity, assessment, analytics, and data
requirements.

##### Learning Analytics Service

The architecture shall support a learning
analytics service.

Analytics responsibilities shall remain
distinguishable from user interface rendering
and learning activity execution.

The analytics service shall support the
processing of applicable educational evidence.

Detailed learning analytics requirements
shall remain traceable to EP-12.

##### Artificial Intelligence Integration

Artificial intelligence services shall remain
separate from mathematical validation.

The architecture shall support an independent
AI integration service.

Core mathematical learning activities shall
remain functional when AI services are
unavailable.

AI service failures shall be handled through
controlled application behavior.

Detailed AI capabilities and pedagogical
requirements shall remain traceable to EP-13.

##### Shared Component Requirements

Shared software components shall follow
consistent design and coding standards.

The architecture shall support:

- Reusable interface components.

- Reusable mathematical components.

- Shared utility functions.

- Consistent naming conventions.

- Consistent coding conventions.

- Documented component responsibilities.

Shared components shall not introduce
unnecessary dependencies between otherwise
independent software modules.

##### Module Dependency Requirements

Software module dependencies shall be
identified and documented.

Module interfaces shall establish clear
responsibilities and interaction boundaries.

Circular module dependencies shall be avoided.

The architecture shall support the controlled
integration of software modules.

##### Testability Requirements

Software modules shall support independent
verification.

The architecture shall facilitate:

- Unit testing.

- Integration testing.

- Mathematical correctness verification.

- Reusability verification.

- Module dependency verification.

- AI service failure testing.

- Production build verification.

Mathematical validation shall be testable
independently of user interface rendering.

##### Documentation Requirements

The modular architecture shall be documented
using appropriate UML diagrams.

Architecture documentation shall include:

- UML component diagram.

- Architectural layers.

- Module responsibilities.

- Module interfaces.

- Module dependencies.

- Teacher and student route organization.

- Reusable mathematical component architecture.

- Learning activity engine architecture.

- Mathematical validation architecture.

- Assessment engine architecture.

- Learning evidence service architecture.

- Learning analytics service architecture.

- Artificial intelligence integration architecture.

- Naming and coding conventions.

Detailed architectural design shall be
established in the System Architecture
Document and corresponding UML artifacts.

##### Technical Verification

Technical verification shall include:

- Existing project structure inspection.

- Architectural layer separation review.

- Module responsibility review.

- Module interface review.

- Mathematical component reusability testing.

- Dynamic mathematical parameter testing.

- Independent mathematical validation testing.

- Isolated module unit testing.

- Module integration testing.

- AI service unavailability testing.

- Circular dependency inspection.

- Production build verification.

- UML documentation review.

##### Test Case Traceability

| Test Case ID | Scenario | Expected Result |
|---|---|---|
| TC-01.04-01 | Reuse a component in two activities | Both activities work |
| TC-01.04-02 | Change mathematical parameters | Activity updates correctly |
| TC-01.04-03 | Validate an answer independently | Correct mathematical result |
| TC-01.04-04 | Test an isolated module | Unit tests pass |
| TC-01.04-05 | Connect two modules | Integration tests pass |
| TC-01.04-06 | AI service unavailable | Core activities remain functional |
| TC-01.04-07 | Review module dependencies | No circular dependencies |
| TC-01.04-08 | Execute production build | Build succeeds |

Existing Test Case identifiers shall be
preserved.

Additional verification procedures shall
be established when necessary to achieve
complete acceptance criteria coverage.

##### Dependencies

| User Story | Dependency |
|---|---|
| US-01.01 | Next.js Configuration |
| US-01.02 | PostgreSQL Database |
| US-01.03 | Prisma ORM |

##### Completion Criteria

US-01.04 shall satisfy the following conditions:

- All acceptance criteria are satisfied.

- Required UML diagrams have been completed.

- Module responsibilities have been documented.

- Required unit and integration tests have passed.

- Component reusability has been verified.

- All associated required test cases have passed.

- Code review has been completed.

- Applicable project Definition of Done
  requirements have been satisfied.

##### Requirements Status

The requirements described in this subsection
are derived from the existing Product Backlog.

Detailed architecture design, module
implementation, UML artifacts, and
verification results shall be maintained
in the corresponding project artifacts.

#### 7.2.5 Development Environments

**User Story:** US-01.05

**Source:** [US-01.05](../backlog/EP-01/US-01.05.md)

##### Purpose

Establish independent software development,
testing, staging, and production environments
to support controlled software development,
verification, validation, and deployment.

Development and testing operations shall
not compromise production services or
educational information.

##### Business Value

The environment architecture shall support:

- Reduction of deployment risks.

- Protection of educational information.

- Prevention of unintended production
  data modifications.

- Early identification of software defects.

- Controlled software releases.

- Software quality throughout the
  development lifecycle.

- Recovery from deployment failures.

##### Environment Architecture

The software development lifecycle shall
incorporate the following environments:

| Environment | Primary Responsibility |
|---|---|
| Development | Software implementation and local verification |
| Testing | Independent software testing |
| Staging | Pre-production deployment verification |
| Production | Operational educational platform |

Each environment shall have clearly defined
responsibilities and configuration requirements.

Detailed infrastructure configuration shall
be established during system architecture
and deployment design.

##### Local Development Environment

A local development environment shall
be available.

The local environment shall support:

- Application execution.

- Software implementation.

- Component development.

- Local database operations.

- Defect identification and correction.

- Local software verification.

Development operations shall not require
unrestricted access to production information.

##### Testing Environment

An independent testing environment shall
be available.

The testing environment shall support:

- Independent database connectivity.

- Automated software testing.

- Unit testing where applicable.

- Integration testing.

- Database operation verification.

- Regression testing.

- Controlled creation, modification,
  and deletion of test records.

Testing operations shall not modify
production educational information.

Synthetic test records should be preferred
over real educational information.

##### Staging Environment

A staging environment shall be available
to support pre-production verification.

The staging environment shall support:

- Verification of deployment procedures.

- Application configuration verification.

- Application functionality verification.

- Integration verification.

- Identification of deployment-related defects.

- Verification of release readiness.

The staging environment shall remain
isolated from production operations.

Production-like configuration should be
used where appropriate without compromising
production information or credentials.

##### Production Environment

A production environment shall be configured
to support the operational platform.

The production environment shall support
authorized access by teachers and students.

Production operations shall remain subject
to applicable security, reliability,
availability, and data protection requirements.

Production configuration shall remain
independent of development and testing
configuration.

##### Environment Isolation Requirements

Development, testing, staging, and production
operations shall remain appropriately isolated.

Each environment shall use independent
database credentials.

Environment isolation shall prevent:

- Unintended production data modification.

- Unintended production data deletion.

- Unauthorized production database access.

- Execution of development operations
  against production information.

- Execution of automated destructive tests
  against production information.

Database access permissions shall be
appropriate to the responsibilities
of each environment.

##### Environment Configuration Requirements

Environment-specific configuration shall
be securely managed.

The application shall support applicable
environment variables for:

- Database connectivity.

- Authentication configuration.

- Application configuration.

- External service configuration.

- Deployment configuration.

Actual environment variable definitions
shall be established during implementation.

Environment-specific configuration shall
remain consistent with the corresponding
environment responsibilities.

##### Security Requirements

Sensitive environment configuration shall
be protected.

The repository shall include an .env.example
file without actual credentials.

Database credentials, authentication secrets,
and other sensitive configuration values
shall not be committed to source control.

Environment configuration documentation
shall not expose actual credentials.

Production credentials shall remain
protected from unauthorized development
and testing operations.

Security requirements shall remain
traceable to the applicable authentication,
authorization, and data protection
requirements.

##### Version Control Requirements

Git branches shall support controlled
software development.

The branching strategy shall remain
consistent with the established project
branching strategy.

Version control shall support:

- Controlled feature development.

- Software change traceability.

- Integration of verified changes.

- Identification of stable software versions.

- Controlled production releases.

- Identification of versions available
  for rollback.

Detailed branch management procedures
shall remain documented in the project
branching strategy.

##### Continuous Integration Requirements

GitHub Actions shall support automated
software testing.

Automated verification shall execute
according to the established continuous
integration workflow.

The continuous integration workflow
shall support applicable:

- Code quality verification.

- TypeScript compilation verification.

- Unit testing.

- Integration testing.

- Database integration testing.

- Production build verification.

Automated testing shall be performed
before production deployment.

Failure of required automated tests
shall prevent production deployment.

Detailed workflow triggers, test commands,
and verification requirements shall be
established during CI/CD implementation.

##### Deployment Requirements

Software deployment shall follow
controlled deployment procedures.

Deployment procedures shall support:

- Verification of deployment readiness.

- Automated testing before production
  deployment.

- Deployment to the staging environment.

- Verification of staging functionality.

- Production deployment approval.

- Identification of deployed software versions.

- Detection of deployment failures.

Production deployment shall not proceed
when mandatory verification or approval
requirements remain unsatisfied.

Detailed deployment approval procedures
shall be established during deployment
architecture design.

##### Deployment Failure Requirements

Deployment failures shall not compromise
the existing stable production version.

Deployment procedures shall support
controlled failure handling.

When a new deployment fails, the previous
stable production version shall remain
available or be restored according to
the applicable recovery procedure.

Deployment verification shall consider
application availability and compatibility
with the corresponding database schema.

Detailed failure detection, deployment
recovery, and availability requirements
shall be established during deployment
design.

##### Rollback Requirements

Rollback procedures shall be established
and documented.

Rollback procedures shall support:

- Identification of the previous stable
  application version.

- Restoration of the previous stable
  application version.

- Verification of restored functionality.

- Verification of applicable database
  compatibility.

- Documentation of rollback results.

Application rollback shall be distinguished
from database recovery.

Restoration of an application version
shall not automatically be interpreted
as restoration of the corresponding
database state.

Database backup and recovery requirements
shall remain traceable to EP-16.

##### Documentation Requirements

Environment configuration shall be documented.

Documentation shall include:

- Local development configuration.

- Testing environment configuration.

- Staging environment configuration.

- Production environment configuration.

- Environment isolation requirements.

- Environment variable configuration.

- Database connectivity configuration.

- Git branching procedures.

- Continuous integration procedures.

- Deployment approval procedures.

- Deployment failure handling procedures.

- Rollback procedures.

- Applicable security requirements.

The project README.md shall be updated
to reflect applicable development and
environment configuration procedures.

Documentation shall remain consistent
with the implemented infrastructure
and deployment architecture.

##### Technical Verification

Technical verification shall include:

- Local environment execution.

- Testing database connectivity.

- Environment isolation verification.

- Production data protection verification.

- Environment credential protection review.

- Repository configuration inspection.

- Continuous integration workflow verification.

- Automated test execution verification.

- Deployment blocking verification.

- Staging deployment verification.

- Deployment failure simulation.

- Rollback execution and verification.

- Environment documentation review.

##### Test Case Traceability

| Test Case ID | Scenario | Expected Result |
|---|---|---|
| TC-01.05-01 | Start local environment | Application runs |
| TC-01.05-02 | Connect to testing database | Connection successful |
| TC-01.05-03 | Modify testing data | Production data unaffected |
| TC-01.05-04 | Push code to development branch | CI workflow executes |
| TC-01.05-05 | Automated test fails | Production deployment blocked |
| TC-01.05-06 | Review repository files | No credentials exposed |
| TC-01.05-07 | Deploy to staging | Application works correctly |
| TC-01.05-08 | Simulate deployment failure | Previous version remains available |
| TC-01.05-09 | Execute rollback | Previous stable version restored |

Existing Test Case identifiers shall be
preserved.

Deployment failure and rollback testing
shall be performed under controlled
conditions.

Verification procedures shall not
unnecessarily compromise production
services or educational information.

Additional verification procedures shall
be established when necessary to achieve
complete acceptance criteria coverage.

##### Dependencies

| User Story | Dependency |
|---|---|
| US-01.01 | Next.js Configuration |
| US-01.02 | PostgreSQL Database |
| US-01.03 | Prisma ORM |
| US-01.04 | Modular Architecture |

##### Related Requirements

Detailed software testing requirements
shall remain traceable to EP-15.

Detailed deployment, continuous integration,
database backup, recovery, monitoring,
and maintenance requirements shall remain
traceable to EP-16.

Related requirements shall not automatically
be interpreted as additional mandatory
User Story dependencies.

##### Completion Criteria

US-01.05 shall satisfy the following conditions:

- All acceptance criteria are satisfied.

- All associated test cases have passed.

- Environment isolation has been verified.

- Security requirements have been validated.

- Deployment procedures have been documented.

- Rollback procedures have been documented.

- Code review has been completed.

- Applicable project Definition of Done
  requirements have been satisfied.

##### Requirements Status

The requirements described in this subsection
are derived from the existing Product Backlog.

Environment configuration, infrastructure
implementation, continuous integration,
deployment procedures, rollback procedures,
and verification results shall be maintained
in the corresponding project artifacts.

#### 7.2.6 Database Migration

**User Story:** US-01.06

**Source:** [US-01.06](../backlog/EP-01/US-01.06.md)

##### Purpose

Migrate the existing MongoDB implementation
to PostgreSQL to establish a structured
relational database architecture.

The migration shall preserve required
application functionality and existing
information when data migration is required.

##### Business Value

The database migration shall support:

- Preservation of existing user information.

- Preservation of authentication functionality.

- Preservation of user registration functionality.

- Protection of existing educational information.

- Establishment of a relational database
  architecture.

- Integration with Prisma ORM.

- Progressive development of future
  educational modules.

- Reduction of migration-related risks.

##### Existing Database Assessment

The existing MongoDB implementation shall
be reviewed before migration.

The assessment shall identify:

- Existing MongoDB collections.

- Existing documents.

- Existing data structures.

- Existing document fields.

- Applicable relationships between records.

- Existing database access operations.

- Application components dependent on MongoDB.

- Existing authentication and registration
  dependencies.

The results of the assessment shall be
documented in the corresponding migration
artifacts.

##### Data Migration Assessment

Existing MongoDB records shall be evaluated
to determine whether data migration is
required.

The migration assessment shall consider:

- Existing user accounts.

- Existing educational information.

- Existing test records.

- Applicable data preservation requirements.

- Data integrity requirements.

- Security and privacy requirements.

The decision concerning which records
require migration shall be documented.

Existing records shall not be discarded
without an appropriate review and
documented approval.

When data migration is not required,
the corresponding justification shall
be documented.

##### Source Database Backup

Existing MongoDB information shall be
securely backed up before migration.

The backup procedure shall support:

- Preservation of existing information.

- Protection of user records.

- Protection of password hashes.

- Protection of sensitive information.

- Availability of backup information
  for recovery when required.

Backup artifacts shall remain protected
from unauthorized access.

Backup artifacts containing sensitive
information shall not be committed
to the source code repository.

Backup availability and applicable
recoverability shall be verified before
migration operations proceed.

##### Data Mapping Requirements

Existing MongoDB fields shall be mapped
to the corresponding PostgreSQL models.

Data mapping shall consider:

- Existing document identifiers.

- User information.

- Email addresses.

- Password hashes.

- User roles.

- Account status information.

- Creation timestamps.

- Applicable relationships.

- Data types.

- Required and optional fields.

- Unique constraints.

- Relational integrity constraints.

Detailed field mappings shall be established
after reviewing the existing MongoDB
collections and the approved PostgreSQL
data model.

Identifier transformation shall preserve
applicable relationships between migrated
records.

Data transformation rules shall be
documented.

##### Data Migration Requirements

When existing records require migration,
a controlled migration procedure shall
be established.

The migration procedure shall support:

- Extraction of existing MongoDB records.

- Transformation of existing data into
  compatible relational structures.

- Loading of transformed records into
  PostgreSQL.

- Validation of migrated information.

- Identification of migration errors.

- Documentation of migration results.

A migration script shall be developed
when required.

The migration procedure shall be tested
in an isolated environment before
execution against operational information.

Migration failures shall not result in
unauthorized modification or loss of
existing source information.

##### User Account Preservation

Existing user accounts shall be preserved
when migration is required.

User account migration shall preserve
applicable:

- User identification information.

- User email addresses.

- Password hashes.

- Teacher roles.

- Student roles.

- Account status information.

- Other required user account attributes.

Existing user account relationships shall
remain consistent with the approved
relational data model.

Migrated user accounts shall remain
subject to applicable authentication
and authorization requirements.

##### Password Hash Preservation

Existing password hashes shall be
preserved securely when user accounts
are migrated.

Password hash migration shall maintain
compatibility with the corresponding
authentication implementation.

Migration procedures shall not expose
password hashes to unauthorized users.

Existing password hashes shall not be
unnecessarily transformed or hashed
again during migration.

Password hash information shall not
be included in unsecured migration
logs or test evidence.

Authentication compatibility shall
be verified after migration.

##### User Role Preservation

Existing teacher and student roles
shall be preserved.

Role transformation shall remain
consistent with the approved user
role representation in PostgreSQL.

Migrated user accounts shall not
receive unauthorized privileges as
a consequence of migration.

Role preservation shall be verified
through database inspection and
applicable authorization testing.

##### Application Data Access Requirements

Existing MongoDB data access operations
shall be replaced with applicable
Prisma ORM operations.

The replacement shall remain consistent
with the established modular architecture.

The application shall use PostgreSQL
as the target relational database.

Database access changes shall preserve
required application behavior.

Detailed implementation shall remain
consistent with US-01.02 and US-01.03.

##### Authentication Migration Requirements

The existing authentication implementation
shall be adapted to use PostgreSQL
through Prisma ORM.

The migration shall include the
applicable modification of:

- auth.ts.

Authentication shall support:

- Retrieval of existing user accounts.

- Verification of valid credentials.

- Rejection of invalid credentials.

- Preservation of applicable user roles.

- Preservation of applicable account
  status restrictions.

- Integration with the established
  authentication and authorization
  architecture.

Existing users shall be able to
authenticate successfully when their
accounts have been migrated.

Detailed authentication requirements
shall remain traceable to EP-02.

##### User Registration Migration Requirements

The existing user registration implementation
shall be adapted to use PostgreSQL
through Prisma ORM.

The migration shall include the
applicable modification of:

- app/api/register/route.ts.

Registration shall support:

- Creation of teacher accounts.

- Creation of student accounts.

- Persistence of valid user information
  in PostgreSQL.

- Secure password hash storage.

- Preservation of applicable role
  information.

- Rejection of duplicate email addresses.

- Controlled handling of database errors.

Detailed registration requirements shall
remain traceable to EP-02.

##### Database Health Endpoint Requirements

The existing database health endpoint
shall be adapted to verify PostgreSQL
connectivity.

The migration shall include the
applicable modification of:

- app/api/health/route.ts.

The health endpoint shall support:

- Verification of database connectivity.

- Identification of database connection
  failures.

- Controlled responses when the database
  is unavailable.

Health endpoint responses shall not
expose sensitive database configuration
or credentials.

##### Data Integrity Requirements

Migrated information shall be validated
against the corresponding source
information and documented transformation
rules.

Migration verification shall consider:

- Record completeness.

- Record consistency.

- Required field preservation.

- User identification consistency.

- Email address preservation.

- Password hash preservation.

- User role preservation.

- Account status preservation.

- Unique constraint compliance.

- Relational integrity.

Differences resulting from approved
data transformations shall be
distinguishable from migration defects.

Migration discrepancies shall be
documented and resolved according
to the applicable defect management
procedures.

##### Security Requirements

Database migration operations shall
remain subject to applicable security
and privacy requirements.

Migration procedures shall protect:

- Database credentials.

- User information.

- Password hashes.

- Educational information.

- Backup artifacts.

- Migration configuration.

- Migration execution results.

Migration operations shall not
introduce unauthorized access to
existing or migrated information.

Access to protected application
resources shall remain subject to
applicable authorization controls.

Sensitive information shall not
be exposed through migration
documentation or verification evidence.

##### Migration Failure Requirements

Migration failures shall be handled
through controlled procedures.

Migration failure handling shall support:

- Identification of migration errors.

- Preservation of original information.

- Prevention of unauthorized access.

- Prevention of unintended data loss.

- Documentation of migration failures.

- Recovery or rollback when required.

Migration operations shall not proceed
to final approval when blocking data
integrity or security defects remain
unresolved.

##### Rollback Requirements

Database migration rollback procedures
shall be established and documented.

Rollback procedures shall support:

- Identification of the previous
  stable application configuration.

- Preservation of original MongoDB
  information.

- Restoration of required previous
  application functionality.

- Verification of restored database
  connectivity.

- Verification of restored authentication
  functionality.

- Verification of restored registration
  functionality.

- Documentation of rollback results.

Rollback procedures shall consider
information created or modified after
the application begins using PostgreSQL.

Rollback shall not be assumed to
automatically preserve records created
after the migration transition.

Detailed transition, recovery, and
rollback procedures shall be established
before operational migration.

##### Regression Testing Requirements

Regression testing shall be performed
after database access changes.

Regression testing shall verify
applicable existing functionality,
including:

- User authentication.

- User registration.

- Teacher account functionality.

- Student account functionality.

- User role preservation.

- Access to protected resources.

- Duplicate email rejection.

- Database health verification.

- Database error handling.

- Existing application functionality.

Regression testing shall be performed
before final migration approval.

Detailed regression testing procedures
shall remain traceable to EP-15.

##### MongoDB Dependency Removal

Obsolete MongoDB dependencies shall
be removed only after successful
migration validation and approval.

Dependency removal shall consider:

- Existing MongoDB connection utilities.

- Existing MongoDB data access operations.

- Obsolete MongoDB package dependencies.

- Obsolete application configuration.

- Applicable documentation references.

- Required recovery and rollback
  artifacts.

MongoDB dependency removal shall not
prevent execution of the approved
rollback procedure.

Removal of obsolete application
dependencies shall not automatically
authorize deletion of original
database information or backups.

##### Documentation Requirements

Database migration procedures shall
be documented.

Documentation shall include:

- Existing MongoDB database assessment.

- Existing data structure documentation.

- Data migration decision.

- Source-to-target field mappings.

- Data transformation rules.

- Backup procedures.

- Migration script documentation,
  when applicable.

- Migration execution procedures.

- Application data access changes.

- Authentication migration procedures.

- Registration migration procedures.

- Database health endpoint changes.

- Data validation procedures.

- Security requirements.

- Migration failure handling.

- Rollback procedures.

- Regression testing results.

- Migration approval evidence.

- MongoDB dependency removal procedures.

Documentation shall remain consistent
with the implemented migration procedure.

##### Technical Verification

Technical verification shall include:

- Existing MongoDB collection inspection.

- Existing data structure review.

- Data migration decision review.

- Source-to-target mapping review.

- Backup availability verification.

- Isolated migration testing.

- Migrated record validation.

- Source and target information comparison.

- Password hash preservation verification.

- User role preservation verification.

- Authentication integration testing.

- User registration integration testing.

- Duplicate email rejection testing.

- Authorization testing.

- Database health endpoint testing.

- Migration failure simulation.

- Rollback verification.

- Regression testing.

- Security verification.

- Obsolete dependency inspection.

- Migration documentation review.

##### Test Case Traceability

| Test Case ID | Scenario | Expected Result |
|---|---|---|
| TC-01.06-01 | Create MongoDB backup | Backup available |
| TC-01.06-02 | Migrate existing users | Records preserved |
| TC-01.06-03 | Compare source and target records | Information matches |
| TC-01.06-04 | Existing user logs in | Authentication successful |
| TC-01.06-05 | Register new teacher | User stored in PostgreSQL |
| TC-01.06-06 | Register new student | User stored in PostgreSQL |
| TC-01.06-07 | Register duplicate email | Registration rejected |
| TC-01.06-08 | Verify user roles | Roles preserved |
| TC-01.06-09 | Access protected resources | Authorization enforced |
| TC-01.06-10 | Check database health endpoint | Connection successful |
| TC-01.06-11 | Simulate migration failure | Original data preserved |
| TC-01.06-12 | Execute rollback | Previous functionality restored |
| TC-01.06-13 | Execute regression tests | Existing functionality works |

Existing Test Case identifiers shall be
preserved.

Test cases associated with existing
record migration shall be evaluated
according to the documented data
migration decision.

When a test case is not applicable,
the corresponding justification shall
be documented.

A test case that has not been executed
shall not be reported as passed.

Migration failure and rollback testing
shall be performed under controlled
conditions.

Additional verification procedures shall
be established when necessary to achieve
complete acceptance criteria coverage.

##### Dependencies

| User Story | Dependency |
|---|---|
| US-01.01 | Next.js Configuration |
| US-01.02 | PostgreSQL Database |
| US-01.03 | Prisma ORM |
| US-01.04 | Modular Architecture |
| US-01.05 | Development Environments |

##### Related Requirements

Authentication and authorization
requirements shall remain traceable
to EP-02.

Software testing requirements shall
remain traceable to EP-15.

Database backup, recovery, deployment,
and maintenance requirements shall
remain traceable to EP-16.

Related requirements shall not
automatically be interpreted as
additional mandatory User Story
dependencies.

##### Completion Criteria

US-01.06 shall satisfy the following
conditions:

- All acceptance criteria are satisfied.

- All applicable associated test cases
  have passed.

- Existing information has been validated.

- Authentication has been verified.

- User registration has been verified.

- Required regression tests have passed.

- Security requirements have been validated.

- Migration procedures have been documented.

- Rollback procedures have been documented.

- Code review has been completed.

- Applicable project Definition of Done
  requirements have been satisfied.

##### Requirements Status

The requirements described in this subsection
are derived from the existing Product Backlog.

Database assessment, data mapping, migration
implementation, authentication integration,
regression testing, security verification,
and migration approval evidence shall be
maintained in the corresponding project
artifacts.

#### 7.2.7 Architectural Dependencies

##### Purpose

Establish the architectural dependencies
between the User Stories associated with
EP-01 — System Architecture.

Architectural dependencies shall support
controlled implementation, integration,
verification, and Sprint Planning.

##### Epic Objective

Establish a scalable, secure and maintainable
software architecture for Trayectoria
Matemática.

**Source:** [EP-01](../backlog/EP-01/epic.md)

##### Epic Scope Traceability

| Epic Scope | User Story | SRS Subsection |
|---|---|---|
| Next.js and TypeScript | US-01.01 | 7.2.1 |
| PostgreSQL | US-01.02 | 7.2.2 |
| Prisma ORM | US-01.03 | 7.2.3 |
| Modular architecture | US-01.04 | 7.2.4 |
| Reusable interactive mathematical engines | US-01.04 | 7.2.4 |
| Development, testing and production environments | US-01.05 | 7.2.5 |
| Database migration | US-01.06 | 7.2.6 |

##### User Story Dependencies

The following dependencies are derived
from the existing Product Backlog.

| User Story | Required Dependencies |
|---|---|
| US-01.01 | None explicitly specified |
| US-01.02 | US-01.01 |
| US-01.03 | US-01.01, US-01.02 |
| US-01.04 | US-01.01, US-01.02, US-01.03 |
| US-01.05 | US-01.01, US-01.02, US-01.03, US-01.04 |
| US-01.06 | US-01.01, US-01.02, US-01.03, US-01.04, US-01.05 |

##### Dependency Matrix

An X indicates an explicitly documented
User Story dependency.

| User Story | US-01.01 | US-01.02 | US-01.03 | US-01.04 | US-01.05 | US-01.06 |
|---|---|---|---|---|---|---|
| US-01.01 | - | | | | | |
| US-01.02 | X | - | | | | |
| US-01.03 | X | X | - | | | |
| US-01.04 | X | X | X | - | | |
| US-01.05 | X | X | X | X | - | |
| US-01.06 | X | X | X | X | X | - |

##### Dependency Analysis

The documented architectural dependency
structure contains:

- Six User Stories.

- Fifteen explicitly documented
  dependency relationships.

- No circular User Story dependencies.

The absence of circular User Story
dependencies does not establish the
absence of circular dependencies
between implemented software modules.

Software module dependencies shall
be verified independently.

##### Architectural Implementation Sequence

The documented dependencies establish
the following implementation sequence:

1. Next.js Configuration.

2. PostgreSQL Database.

3. Prisma ORM.

4. Modular Architecture.

5. Development Environments.

6. Database Migration.

This sequence represents the current
Product Backlog dependency baseline.

The sequence shall not automatically
be interpreted as six separate Sprints.

##### Dependency Management Requirements

Architectural dependencies shall be
identified, documented, and maintained.

Dependency management shall support:

- Identification of technical prerequisites.

- Controlled software implementation.

- Software component integration.

- Identification of implementation risks.

- Sprint Planning.

- Verification planning.

- Requirements traceability.

- Change impact analysis.

Dependencies shall remain consistent
with the approved software architecture
and Product Backlog.

##### Sprint Planning Requirements

Architectural dependencies shall be
considered during Product Backlog
refinement and Sprint Planning.

Dependent User Stories may be selected
within the same Sprint when:

- Their implementation sequence is defined.

- Required prerequisites are identified.

- Dependency-related risks are evaluated.

- Available development capacity is
  sufficient.

- The Sprint Goal remains achievable.

A User Story shall not enter active
implementation while an unresolved
dependency prevents its implementation.

Dependency management shall remain
consistent with the project Definition
of Ready and Sprint Planning guidelines.

##### Verification Requirements

Architectural dependency verification
shall include:

- Review of documented User Story
  dependencies.

- Review of architectural prerequisites.

- Review of implementation sequence.

- Identification of circular User Story
  dependencies.

- Review of software module dependencies.

- Verification of applicable integration
  requirements.

- Review of dependency-related risks.

Detailed software module dependencies
shall be established in the System
Architecture Document and corresponding
UML artifacts.

##### Epic Definition of Done

EP-01 shall satisfy the following
original completion criteria:

- Architecture documented.

- Database connection verified.

- Automated tests passed.

- Security requirements validated.

All applicable User Story completion
criteria and project Definition of Done
requirements shall also be satisfied
before Epic completion.

Requirements documentation alone shall
not establish Epic completion.

##### Requirements Status

The architectural dependencies described
in this subsection are derived from
the existing Product Backlog.

The Epic scope is represented in the
corresponding SRS subsections.

Detailed architectural design,
implementation, software verification,
and Epic completion evidence remain
subject to subsequent development
activities.

#### 7.2.8 Requirements Traceability

##### Purpose

Establish requirements traceability for
EP-01 — System Architecture.

Requirements traceability shall support
the identification, implementation,
verification, validation, and controlled
evolution of architectural requirements.

Traceability shall remain consistent with
the established project requirements
traceability guidelines.

##### Source Artifacts

The requirements associated with EP-01
are derived from the following artifacts:

- EP-01 — System Architecture.

- US-01.01 — Next.js Configuration.

- US-01.02 — PostgreSQL Database.

- US-01.03 — Prisma ORM.

- US-01.04 — Modular Architecture.

- US-01.05 — Development Environments.

- US-01.06 — Database Migration.

The original Product Backlog shall remain
the source of the existing User Story
identifiers, Acceptance Criteria, Technical
Tasks, Test Cases, and completion criteria.

##### Traceability Structure

Architectural requirements shall remain
traceable to applicable:

- Epic identifiers.

- User Story identifiers.

- SRS subsections.

- Detailed requirement identifiers.

- Acceptance Criteria.

- Architectural components.

- Database models.

- Implementation artifacts.

- Test Case identifiers.

- Test execution results.

- Verification evidence.

- Defect records.

- Software versions.

- Git commits.

- Approval records.

Traceability relationships shall be
established progressively throughout
the software development lifecycle.

##### User Story Traceability Matrix

| Epic | User Story | SRS Subsection | Architectural Responsibility |
|---|---|---|---|
| EP-01 | US-01.01 | 7.2.1 | Application foundation |
| EP-01 | US-01.02 | 7.2.2 | Relational database |
| EP-01 | US-01.03 | 7.2.3 | Data access layer |
| EP-01 | US-01.04 | 7.2.4 | Modular software architecture |
| EP-01 | US-01.05 | 7.2.5 | Environment and deployment architecture |
| EP-01 | US-01.06 | 7.2.6 | Database migration |

##### Consolidated Requirements Baseline

| User Story | Acceptance Criteria | Technical Tasks | Test Cases | Definition of Done Criteria |
|---|---|---|---|---|
| US-01.01 | 9 | 7 | 4 | 4 |
| US-01.02 | 9 | 9 | 8 | 5 |
| US-01.03 | 10 | 10 | 10 | 6 |
| US-01.04 | 11 | 14 | 8 | 6 |
| US-01.05 | 11 | 11 | 9 | 6 |
| US-01.06 | 14 | 15 | 13 | 8 |
| Total | 64 | 66 | 52 | 35 |

These quantities represent the original
User Story baseline.

Additional requirements, Acceptance
Criteria, and Test Cases may be
established during controlled
requirements refinement.

Definition of Done criteria represent
completion conditions and shall not
automatically be classified as
functional requirements.

##### Test Case Traceability Matrix

| User Story | SRS Subsection | Existing Test Case Range | Test Case Count |
|---|---|---|---|
| US-01.01 | 7.2.1 | TC-01.01-01 to TC-01.01-04 | 4 |
| US-01.02 | 7.2.2 | TC-01.02-01 to TC-01.02-08 | 8 |
| US-01.03 | 7.2.3 | TC-01.03-01 to TC-01.03-10 | 10 |
| US-01.04 | 7.2.4 | TC-01.04-01 to TC-01.04-08 | 8 |
| US-01.05 | 7.2.5 | TC-01.05-01 to TC-01.05-09 | 9 |
| US-01.06 | 7.2.6 | TC-01.06-01 to TC-01.06-13 | 13 |
| Total | | | 52 |

Existing Test Case identifiers shall
be preserved.

The detailed Test Case definitions
remain documented in the corresponding
User Stories and SRS subsections.

##### Architectural Quality Traceability

| Quality Attribute | Supporting User Stories |
|---|---|
| Scalability | US-01.02, US-01.03, US-01.04 |
| Maintainability | US-01.01, US-01.03, US-01.04, US-01.05 |
| Security | US-01.01, US-01.02, US-01.03, US-01.05, US-01.06 |
| Reliability | US-01.02, US-01.03, US-01.05, US-01.06 |
| Reusability | US-01.03, US-01.04 |
| Testability | US-01.04, US-01.05 |
| Data integrity | US-01.02, US-01.03, US-01.06 |
| Recoverability | US-01.05, US-01.06 |
| Extensibility | US-01.04 |

The identified relationships represent
architectural quality contributions.

They do not establish that the
corresponding quality attributes have
been successfully achieved.

Detailed and measurable quality
requirements shall be established
in the applicable non-functional
requirements.

##### Forward Traceability

Forward traceability shall support
navigation from original architectural
requirements to corresponding:

- Architectural design.

- Database design.

- Software implementation.

- Acceptance Criteria.

- Test Cases.

- Verification evidence.

Forward traceability shall support
identification of requirements that
remain unimplemented or unverified.

##### Backward Traceability

Backward traceability shall support
navigation from implementation and
verification artifacts to their
corresponding requirements.

Backward traceability shall support
identification of:

- Software components without
  documented requirements.

- Test Cases without documented
  verification objectives.

- Unnecessary implementation scope.

- Unapproved architectural changes.

- Defects affecting existing
  requirements.

##### Acceptance Criteria Traceability

Each applicable Acceptance Criterion
shall remain traceable to one or more
appropriate verification procedures.

Verification procedures may include:

- Automated software tests.

- Manual software tests.

- Document inspection.

- Code inspection.

- Architecture inspection.

- Database inspection.

- Security verification.

- Integration verification.

- Deployment verification.

- Recovery verification.

An Acceptance Criterion may require
multiple verification procedures.

A verification procedure may address
multiple Acceptance Criteria.

The detailed Acceptance Criterion
mapping shall be established during
requirements refinement and test design.

##### Traceability Coverage

Traceability coverage shall be evaluated
using explicit relationships between
requirements and corresponding artifacts.

Coverage evaluation shall distinguish:

- User Story documentation coverage.

- Requirements design coverage.

- Requirements implementation coverage.

- Acceptance Criteria verification coverage.

- Test Case design coverage.

- Test execution coverage.

- Test pass rate.

- Verified requirements coverage.

The number of existing Test Cases
divided by the number of Acceptance
Criteria shall not be interpreted
as Acceptance Criteria coverage.

Coverage calculations shall remain
consistent with the established
project requirements traceability
guidelines.

##### Verification Evidence

Verification evidence shall identify
applicable:

- User Story identifier.

- Requirement identifier.

- Acceptance Criterion identifier.

- Test Case identifier.

- Verification method.

- Expected result.

- Actual result.

- Execution status.

- Execution date.

- Testing environment.

- Tested software version.

- Relevant Git commit.

- Associated defect records.

- Verification evidence location.

Verification evidence shall not expose
database credentials, password hashes,
personal information, or sensitive
educational information.

##### Test Execution Status

Test execution status shall remain
distinguishable from requirements
documentation status.

A documented Test Case shall not
automatically be considered executed.

An unexecuted Test Case shall not
be reported as passed.

A Test Case that is not applicable
shall have a documented justification.

User Story Test Status shall remain
consistent with the established
project workflow.

##### Change Impact Analysis

Changes to architectural requirements
shall be evaluated for their impact
on applicable:

- User Stories.

- Acceptance Criteria.

- Architectural dependencies.

- Software components.

- Database models.

- Database migrations.

- Authentication and authorization.

- Mathematical resource architecture.

- Development environments.

- Deployment procedures.

- Test Cases.

- Verification evidence.

- Project documentation.

Approved changes shall be reflected
in the corresponding requirements
and traceability artifacts.

Previously collected verification
evidence shall be reviewed when
requirements or implementations change.

##### Epic Completion Traceability

| Epic Completion Criterion | Required Evidence |
|---|---|
| Architecture documented | Approved architecture documentation and applicable UML artifacts |
| Database connection verified | Successful database connectivity verification |
| Automated tests passed | Successful execution of required automated tests |
| Security requirements validated | Applicable security verification and validation evidence |

Epic completion shall also require
satisfaction of applicable User Story
completion criteria and the project
Definition of Done.

Requirements documentation alone shall
not establish Epic completion.

##### Related Documentation

Requirements traceability shall remain
consistent with:

- [Requirements Traceability](../project-management/requirements-traceability.md)

- [Definition of Ready](../project-management/definition-of-ready.md)

- [Definition of Done](../project-management/definition-of-done.md)

- [Project Workflow](../project-management/workflow.md)

- [Sprint Planning](../project-management/sprint-planning.md)

Detailed system architecture, UML,
database design, testing strategy,
and implementation artifacts shall
incorporate applicable traceability
relationships.

##### Requirements Status

The six User Stories associated with
EP-01 have been represented in the
corresponding SRS subsections.

The existing baseline contains:

- 64 Acceptance Criteria.

- 66 Technical Tasks.

- 52 Test Cases.

- 35 User Story Definition of Done
  criteria.

- 15 explicit User Story dependencies.

Detailed requirement identification,
Acceptance Criterion mapping,
architecture design, implementation,
test execution, and verification
evidence remain subject to subsequent
development activities.

This subsection establishes the
initial Epic-level requirements
traceability baseline.



---