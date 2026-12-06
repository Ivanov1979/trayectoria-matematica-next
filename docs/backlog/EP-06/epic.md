## Epic Overview

Design and implement a comprehensive course management
module that allows teachers to manage their mathematics
courses, student enrollment, individual learning evidence,
assessment results and independent assessment weightings
for each learning objective.

## Business Value

Provide teachers with a centralized environment to manage
the administrative and pedagogical information associated
with their courses while maintaining curricular alignment,
student data integrity and individual learning continuity.

## Pedagogical Foundations

- Chilean National Curriculum (MINEDUC).
- Learning Objectives (OA).
- Assessment Indicators.
- Mathematical Skills.
- Bloom's Revised Taxonomy.
- Progressive Learning Trajectories.
- Formative Assessment.
- Summative Assessment.
- Assessment for Learning.
- Personalized Reinforcement.
- Evidence-Based Teaching.

## Objectives

- Enable teachers to create and manage mathematics courses.
- Establish relationships between teachers and students.
- Associate courses with the applicable curriculum.
- Manage student enrollment.
- Centralize individual learning evidence.
- Monitor mathematical learning processes.
- Organize assessment results by learning objective.
- Support independent assessment weightings for each OA.
- Preserve historical student learning evidence.
- Support pedagogical decision-making.
- Protect individual student information.

## Module Name

Mis cursos

All user-facing content must be displayed in Spanish
using the es-CL locale.

## Module Structure

### Mis cursos

- Crear curso.
- Seleccionar curso.

### Selected Course

- Estudiantes.
- Proceso de aprendizaje.
- Resultados de evaluaciones.
- Editar curso.

## Functional Requirements

- FR-06-01: Allow teachers to create mathematics courses.
- FR-06-02: Allow teachers to edit authorized courses.
- FR-06-03: Associate courses with an educational institution.
- FR-06-04: Associate courses with an academic year.
- FR-06-05: Associate courses with a grade level.
- FR-06-06: Associate courses with a section.
- FR-06-07: Associate courses with a subject.
- FR-06-08: Associate courses with the applicable curriculum.
- FR-06-09: Establish authorized teacher-course relationships.
- FR-06-10: Manage student enrollment.
- FR-06-11: Prevent duplicate student enrollment.
- FR-06-12: Display enrolled students.
- FR-06-13: Support student search and filtering.
- FR-06-14: Display individual student learning information.
- FR-06-15: Retrieve learning activities by OA.
- FR-06-16: Retrieve mathematical learning evidence.
- FR-06-17: Organize learning evidence by mathematical skill.
- FR-06-18: Organize learning evidence by cognitive process.
- FR-06-19: Display individual learning activity attempts.
- FR-06-20: Identify unfinished learning activities.
- FR-06-21: Identify activities requiring reinforcement.
- FR-06-22: Provide access to personalized reinforcement guides.
- FR-06-23: Display assessment results by learning objective.
- FR-06-24: Distinguish diagnostic, formative and summative evidence.
- FR-06-25: Display formative assessment achievement percentages.
- FR-06-26: Display authorized summative assessment grades.
- FR-06-27: Configure independent assessment weightings for each OA.
- FR-06-28: Validate assessment weighting configurations.
- FR-06-29: Calculate weighted grades using approved grading policies.
- FR-06-30: Preserve original assessment results.
- FR-06-31: Preserve historical learning evidence.
- FR-06-32: Prevent unauthorized course access.
- FR-06-33: Prevent unauthorized student information access.
- FR-06-34: Support course archiving.
- FR-06-35: Implement loading, empty and error states.
- FR-06-36: Support computers and tablets.
- FR-06-37: Support accessible navigation and data tables.
- FR-06-38: Display all user-facing content in Spanish.

## Course Information

Each course must contain the information necessary
to establish its administrative and curricular context.

Proposed attributes:

- Course identifier.
- Course name.
- Educational institution.
- Academic year.
- Grade level.
- Section.
- Subject.
- Authorized teacher.
- Applicable curriculum version.
- Course status.
- Creation date.
- Last modification date.

Example:

- Institution: Colegio Ejemplo.
- Academic year: 2027.
- Grade level: 6° básico.
- Section: A.
- Subject: Matemática.

## Student Enrollment

The system must establish an explicit relationship
between a student and a course.

Enrollment must remain independent from the student's
authentication account.

Removing a student from a course must not automatically
delete the student's account or historical learning evidence.

Enrollment requirements include:

- Authorized enrollment.
- Duplicate enrollment prevention.
- Enrollment status.
- Enrollment date.
- Historical enrollment preservation.
- Course-specific authorization.

The enrollment mechanism will be defined in US-06.03.

## Estudiantes

Provide teachers with access to the students enrolled
in the selected course.

The interface must support:

- Student list.
- Student search.
- Student enrollment status.
- Individual student selection.
- Authorized enrollment management.
- Access to individual learning information.

The system must not expose student passwords or
unnecessary authentication information.

## Proceso de aprendizaje

Provide access to mathematical learning evidence
generated through interactive learning activities.

Learning activities are designed to develop mathematical
skills and understanding rather than generate formal grades.

The teacher must be able to examine learning evidence
through two complementary navigation approaches.

### Navigation by Learning Objective

Learning Objective
    -> Mathematical Skill
        -> Cognitive Process
            -> Learning Activity
                -> Individual Student Evidence

### Navigation by Student

Student
    -> Learning Objective
        -> Mathematical Skill
            -> Cognitive Process
                -> Learning Activity
                    -> Individual Learning Evidence
                    -> Personalized Reinforcement Guide

Available learning evidence may include:

- Assigned learning activities.
- Completed learning activities.
- Unfinished learning activities.
- Mathematical responses.
- Recorded attempts.
- Mathematical errors.
- Achievement percentages.
- Pedagogical hint usage.
- Reinforcement requirements.

Completion must remain independent from achievement.

Missing evidence must remain distinguishable from
recorded zero achievement.

Learning activities must not automatically generate
formal grades.

## Personalized Reinforcement

The teacher must be able to identify students who
require additional mathematical practice.

Reinforcement must consider:

- Attempted activities with achievement below 100%.
- Unsuccessful mathematical attempts.
- Unfinished attempted activities.
- Documented mathematical difficulties.

The teacher must be able to access personalized
reinforcement guides based on available evidence.

Guide generation will be implemented in EP-14.

## Resultados de evaluaciones

Provide a structured assessment results matrix
for the selected course.

Assessment results must be organized by learning
objective.

The interface must distinguish:

### Diagnostic Assessments

- Initial learning evidence.
- Identification of prior mathematical understanding.
- Identification of learning difficulties.

Diagnostic results must remain independent from
formal grading unless an approved policy states otherwise.

### Formative Assessments

- Achievement percentages.
- Evidence of mathematical understanding.
- Progress monitoring.
- Identification of learning difficulties.

### Summative Assessments

- Obtained points.
- Available points.
- Achievement percentages.
- Authorized formal grades.

The original assessment results must remain available.

## Assessment Results Matrix

The matrix must support:

- Student rows.
- Assessment columns.
- Assessment grouping by learning objective.
- Assessment type identification.
- Individual assessment results.
- Learning objective achievement.
- Independent learning objective grades.
- Appropriate missing-evidence indicators.
- Learning objective filters.
- Assessment type filters.

Assessment results must be retrieved from the
authoritative assessment results service.

## Independent Assessment Weightings

Each learning objective must support an independent
assessment weighting configuration.

Example:

OA 05:

- Formative assessment weighting: 30%.
- Summative assessment weighting: 70%.

OA 09:

- Formative assessment weighting: 40%.
- Summative assessment weighting: 60%.

OA 13:

- Formative assessment weighting: 20%.
- Summative assessment weighting: 80%.

Weighting configurations must not automatically
apply to every learning objective.

For an active formative and summative weighting
configuration:

Formative weighting + Summative weighting = 100%

The system must support zero weighting for either
assessment category when permitted by the grading policy.

## Weighted Grade Calculation

The proposed general calculation is:

OA Grade =
(Formative Grade * Formative Weight) +
(Summative Grade * Summative Weight)

Formative percentages must be converted to the
applicable grading scale using an approved grading
policy before contributing to a weighted grade.

The system must preserve:

- Original formative achievement percentages.
- Original summative assessment results.
- Applied grading policy.
- Applied weighting configuration.
- Calculated learning objective grade.

The system must not overwrite original evidence
with calculated grades.

## Multi-OA Assessment Requirements

An assessment may evaluate multiple learning objectives.

The system must associate assessment questions
and available points with their corresponding OA.

Learning objective results must be derived from
the relevant assessment evidence.

The system must not automatically assign the
complete assessment grade to every associated OA.

Multi-OA scoring and question allocation policies
will be defined in EP-10 and EP-12.

## Course Lifecycle

Proposed course statuses:

- ACTIVE.
- ARCHIVED.

Active courses support authorized administrative
and pedagogical operations.

Archived courses preserve historical information.

Archiving must not automatically delete:

- Student enrollment history.
- Learning activity evidence.
- Assessment results.
- Learning objective grades.
- Reinforcement records.
- Curriculum associations.

Course restoration and permanent deletion policies
require separate authorization and validation.

## Proposed Domain Entities

- Institution.
- AcademicYear.
- Course.
- TeacherProfile.
- TeacherCourse.
- StudentProfile.
- StudentEnrollment.
- GradeLevel.
- Subject.
- CurriculumVersion.
- LearningObjective.
- StudentActivityProgress.
- ActivityAttempt.
- AssessmentAssignment.
- AssessmentResult.
- LearningObjectiveAssessmentResult.
- CourseLearningObjectiveWeighting.
- GradingPolicy.

These entities must reuse the authoritative domain
models defined in previous and related Epics.

## Security and Privacy Requirements

- Require authenticated teacher sessions.
- Validate teacher authorization on the server.
- Validate course ownership or authorized access.
- Validate student enrollment relationships.
- Prevent unauthorized course modification.
- Prevent unauthorized enrollment modification.
- Prevent access to unrelated student information.
- Prevent unauthorized assessment result modification.
- Prevent unauthorized grading policy modification.
- Preserve historical learning evidence.
- Protect student personal information.
- Minimize unnecessary data exposure.
- Record significant administrative changes.
- Clear private course information after logout.

## Non-Functional Requirements

- Usability: Provide intuitive course management.
- Accessibility: Target WCAG 2.2 Level AA conformance.
- Responsiveness: Support computers and tablets.
- Security: Protect course and student information.
- Privacy: Apply appropriate student data protection.
- Performance: Retrieve course information efficiently.
- Scalability: Support multiple courses and students.
- Reliability: Preserve authoritative learning evidence.
- Data Integrity: Maintain valid relational associations.
- Maintainability: Use reusable domain services.
- Auditability: Preserve significant administrative changes.
- Localization: Display user-facing content in Spanish.
- Testability: Validate business logic independently.

## User Stories

- [ ] US-06.01 - Create Mathematics Course
- [ ] US-06.02 - Edit Course Information
- [ ] US-06.03 - Student Enrollment Management
- [ ] US-06.04 - Course Student List
- [ ] US-06.05 - Individual Learning Evidence
- [ ] US-06.06 - Assessment Results by Learning Objective
- [ ] US-06.07 - Independent Assessment Weightings by OA

## Dependencies

- EP-01 - System Architecture
- EP-02 - Authentication and Authorization
- EP-03 - Curricular Architecture
- EP-04 - Teacher Interface
- EP-05 - Student Interface

## Related Epics

- EP-07 - Interactive Mathematical Resources
- EP-08 - Learning Activity Engine
- EP-09 - Practicar para aprender
- EP-10 - Assessment Management
- EP-11 - Assessment Correction
- EP-12 - Learning Analytics
- EP-13 - Pedagogical AI
- EP-14 - Personalized Reinforcement
- EP-15 - Software Quality and Testing
- EP-16 - Deployment and Maintenance

## Definition of Done

- [ ] All associated User Stories completed.
- [ ] Course creation and editing implemented.
- [ ] Student enrollment management implemented.
- [ ] Course student list implemented.
- [ ] Individual learning evidence integrated.
- [ ] Assessment results organized by OA.
- [ ] Independent OA weightings implemented.
- [ ] Grading policies validated.
- [ ] Original assessment evidence preserved.
- [ ] Historical learning evidence preserved.
- [ ] Teacher authorization validated.
- [ ] Course data isolation validated.
- [ ] Student privacy requirements validated.
- [ ] Responsive design validated.
- [ ] Accessibility requirements validated.
- [ ] Spanish localization validated.
- [ ] Database relationships documented.
- [ ] Business logic documented.
- [ ] UML diagrams completed.
- [ ] Unit tests passed.
- [ ] Integration tests passed.
- [ ] End-to-end tests passed.
- [ ] Security tests passed.
- [ ] Performance tests passed.
- [ ] Mathematical validation completed.
- [ ] Pedagogical validation completed.
- [ ] User acceptance testing completed.
- [ ] Requirements traceability matrix updated.
- [ ] Technical documentation updated.
- [ ] Code reviewed.
- [ ] No unresolved critical defects.
