## Epic Objective

Design and implement a personalized, interactive,
accessible and responsive student interface that
supports progressive mathematical learning, assigned
learning activities, assessments and individual
learning progress.

## Business Value

Provide students with a structured learning environment
that promotes mathematical understanding, autonomy,
skill development and meaningful learning.

## Pedagogical Foundations

- Chilean National Curriculum (MINEDUC).
- Learning Objectives (OA).
- Assessment Indicators.
- Mathematical Skills.
- Bloom's Revised Taxonomy.
- Concrete-Pictorial-Abstract Approach (CPA).
- Progressive Learning Trajectories.
- Formative Assessment.
- Immediate Feedback.
- Metacognition.
- Personalized Reinforcement.
- AI-Assisted Learning.

## Design Principles

- Student-centered learning.
- Learning through exploration.
- Learning through interaction.
- Progressive mathematical challenges.
- Visual mathematical representations.
- Meaningful mathematical feedback.
- Learning from mistakes.
- Development of student autonomy.
- Minimalist visual design.
- Accessible interactions.
- Spanish localization (es-CL).

## Student Navigation Structure

### Inicio

- Personalized welcome message.
- Student name.
- Educational level.
- Access to available learning trajectories.
- Direct access to assigned learning activities.
- Direct access to assigned assessments.

### Mi trayectoria

- Display available mathematical learning trajectories.
- Organize learning trajectories by learning objective.
- Display progressive learning activities.
- Identify completed activities.
- Identify activities in progress.
- Identify pending activities.
- Resume available learning activities.
- Display trajectory completion progress.

### Practicar para aprender

- Display assigned learning activities.
- Explore mathematical concepts.
- Manipulate interactive mathematical resources.
- Develop mathematical representations.
- Solve mathematical challenges.
- Receive immediate feedback.
- Retry unsuccessful activities.
- Request pedagogical AI assistance.
- Continue progressive learning activities.

### Mis evaluaciones

- Display assigned diagnostic assessments.
- Display assigned formative assessments.
- Display assigned summative assessments.
- Display assigned rapid formative assessments.
- Access available digital assessments.
- Review assessment status.
- Review published assessment results.
- Distinguish pending and completed assessments.

### Mi progreso

- Display learning progress across learning objectives.
- Display completed learning activities.
- Display activities requiring reinforcement.
- Display individual learning achievement.
- Distinguish practice evidence from assessment results.
- Access personalized reinforcement guides.
- Print personalized reinforcement guides.
- Resume unfinished learning activities.

### Cerrar sesión

- Secure session termination.
- Preserve previously saved learning progress.

## Scope

- Personalized student home page.
- Shared student interface.
- Student navigation.
- Mathematical learning trajectory visualization.
- Assigned learning activity interface.
- Assigned assessment interface.
- Individual learning progress interface.
- Learning activity resumption.
- Personalized reinforcement integration.
- Pedagogical AI integration.
- Responsive computer and tablet interfaces.
- Accessible mathematical interactions.
- Spanish localization.

## User Stories

- [ ] US-05.01 - Personalized Student Home Page
- [ ] US-05.02 - Student Learning Trajectory
- [ ] US-05.03 - Assigned Learning Activities
- [ ] US-05.04 - Assigned Assessments
- [ ] US-05.05 - Individual Learning Progress
- [ ] US-05.06 - Resume Unfinished Learning Activities

## Pedagogical Requirements

- Learning activities must develop mathematical skills.
- Learning activities must align with learning objectives.
- Learning activities must align with assessment indicators.
- Learning activities must support progressive learning.
- Students must be able to explore mathematical concepts.
- Students must be able to manipulate mathematical objects.
- Students must be able to construct mathematical representations.
- Students must receive meaningful feedback.
- Students must be able to retry unsuccessful activities.
- Learning activities must not generate formal grades.
- Mistakes must be treated as learning opportunities.
- Activity completion must not automatically imply mastery.
- Learning progress must be based on recorded evidence.
- Pedagogical AI must guide students without directly
  revealing answers to active learning challenges.
- Personalized reinforcement must address identified
  learning difficulties.

## Student Interface Requirements

The student interface must not display unnecessary
technical or pedagogical metadata.

The following classifications must remain internal
or available through authorized teacher interfaces:

- Assessment indicator identifiers.
- Mathematical skill classifications.
- Bloom's taxonomy classifications.
- SIMCE-style question classifications.
- Internal database identifiers.
- Teacher-only pedagogical alerts.
- Information belonging to other students.

The student interface must not contain:

- Teacher account configuration.
- Course administration functions.
- Assessment construction tools.
- Teacher learning analytics.
- Student ranking tables.

## Learning Progress Requirements

The system must distinguish between:

- Activity completion.
- Mathematical achievement.
- Formal assessment results.
- Missing learning evidence.
- Learning difficulties.
- Personalized reinforcement requirements.

Learning activity achievement must not be converted
automatically into formal assessment grades.

## Personalized Reinforcement Requirements

- Identify attempted activities with achievement below 100%.
- Identify unfinished activities requiring reinforcement.
- Generate reinforcement exercises based on identified difficulties.
- Preserve alignment with the original learning objective.
- Provide printable reinforcement materials in Spanish.
- Allow students to access their authorized reinforcement guides.

Full reinforcement generation will be implemented in EP-14.

## Architectural Requirements

- Implement a shared student layout.
- Separate student and teacher interfaces.
- Implement reusable React components.
- Protect student-specific routes.
- Enforce server-side authorization.
- Retrieve only authorized student information.
- Retrieve only available or assigned learning resources.
- Preserve individual learning evidence.
- Preserve saved learning activity progress.
- Integrate the curricular architecture.
- Integrate the learning activity engine.
- Integrate assessment management.
- Integrate personalized reinforcement.
- Integrate pedagogical AI assistance.
- Support loading, empty and error states.
- Maintain consistent visual design tokens.

## Non-Functional Requirements

- Usability: Students must easily understand available functions.
- Accessibility: Target WCAG 2.2 Level AA conformance.
- Responsiveness: Support computers and tablets.
- Performance: Interactive activities must respond efficiently.
- Security: Student information must be protected.
- Privacy: Students must only access their authorized information.
- Reliability: Saved learning progress must remain available.
- Maintainability: Interface components must be reusable.
- Scalability: Support additional grades and learning objectives.
- Data Integrity: Student learning evidence must be preserved.
- Localization: All user-facing content must be in Spanish.
- Testability: Student interface components must be independently testable.

## Security and Privacy Requirements

- Students must access only their own learning evidence.
- Students must access only authorized learning activities.
- Students must access only their assigned assessments.
- Students must not modify formal assessment results.
- Students must not access teacher-only information.
- Students must not access another student's personal information.
- Protected operations must validate authorization on the server.
- Student data collection must be limited to educational needs.
- Pedagogical AI must receive only necessary authorized information.
- Student information must be protected according to
  applicable privacy requirements.
- Logout must clear private client-side information.

## Testing Strategy

- Component unit testing.
- Integration testing.
- End-to-end testing.
- Authorization testing.
- Data isolation testing.
- Learning progress persistence testing.
- Responsive design testing.
- Accessibility testing.
- Mathematical validation.
- Pedagogical validation.
- User acceptance testing.
- Spanish localization testing.

## Dependencies

- EP-01 - System Architecture
- EP-02 - Authentication and Authorization
- EP-03 - Curricular Architecture
- EP-04 - Teacher Interface

## Related Epics

- EP-06 - Course Management
- EP-07 - Interactive Mathematical Resources
- EP-08 - Learning Activity Engine
- EP-09 - Practicar para aprender
- EP-10 - Assessment Management
- EP-11 - Assessment Correction
- EP-12 - Learning Analytics
- EP-13 - Pedagogical AI
- EP-14 - Personalized Reinforcement
- EP-15 - Software Quality and Testing

## Definition of Done

- [ ] All six user stories completed.
- [ ] Student interface architecture documented.
- [ ] Shared student layout implemented.
- [ ] Personalized student home page implemented.
- [ ] Student navigation implemented.
- [ ] Learning trajectory interface implemented.
- [ ] Assigned learning activity interface implemented.
- [ ] Assigned assessment interface implemented.
- [ ] Individual learning progress interface implemented.
- [ ] Learning activity resumption implemented.
- [ ] Student authorization validated.
- [ ] Student data isolation validated.
- [ ] Learning progress persistence validated.
- [ ] Responsive design validated.
- [ ] Accessibility requirements validated.
- [ ] Spanish localization validated.
- [ ] Unit tests passed.
- [ ] Integration tests passed.
- [ ] End-to-end tests passed.
- [ ] Security tests passed.
- [ ] Pedagogical validation completed.
- [ ] User acceptance testing completed.
- [ ] Requirements traceability matrix updated.
- [ ] Documentation updated.
- [ ] Code reviewed.
- [ ] No unresolved critical defects.

Full mathematical activity execution, assessment processing,
pedagogical AI and reinforcement generation will be
implemented in their corresponding Epics.
