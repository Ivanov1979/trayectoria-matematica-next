from pathlib import Path
import re
import hashlib

ROOT = Path(__file__).resolve().parents[1]
REQ = ROOT / "docs" / "requirements"

SOURCE = REQ / (
    "software-requirements-specification.generated-v5.md"
)

TARGET = REQ / (
    "software-requirements-specification.complete-v5.md"
)

ORIGINAL = REQ / (
    "srs-foundation.md"
)

APPENDIX = """
---

## 8. Non-Functional Requirements

### 8.1 Security

- The system shall enforce authentication and server-side
  authorization for protected operations.
- Access shall be restricted according to user roles,
  ownership, enrollment, and assignment relationships.
- Passwords shall be securely hashed.
- Credentials and secrets shall not be committed to
  version control.
- Sensitive operations shall be subject to security testing.

### 8.2 Privacy

- The system shall minimize the collection and exposure
  of personal information.
- Student learning evidence shall only be accessible
  to authorized users.
- Automated tests shall use synthetic data.
- AI services shall receive only the information
  necessary for their pedagogical purpose.

### 8.3 Performance

- Interactive mathematical resources shall provide
  responsive user interactions.
- Database operations shall support efficient retrieval
  of curricular and learning evidence.
- Performance shall be evaluated through load testing.
- Quantitative performance thresholds remain subject
  to architectural refinement and validation.

### 8.4 Reliability and Data Integrity

- Mathematical calculations shall produce consistent
  results for equivalent inputs.
- Failed operations shall not silently corrupt
  learning evidence.
- Assessment results shall remain associated with
  their applicable assessment versions.
- Backup and recovery procedures shall be documented
  and tested.

### 8.5 Accessibility and Usability

- The system shall provide responsive interfaces.
- Mathematical interactions shall include accessible
  alternatives where necessary.
- WCAG 2.2 AA is the proposed accessibility target.
- Accessibility shall be evaluated through automated
  and manual verification.

### 8.6 Maintainability

- The system shall follow a modular architecture.
- Mathematical resources shall be reusable.
- Business logic shall be separated from presentation
  and persistence responsibilities.
- Requirements, source code, and tests shall remain
  traceable through stable identifiers.

### 8.7 Scalability

- The architecture shall support progressive growth
  in users, courses, activities, and assessments.
- Capacity targets shall be established through
  architectural analysis and performance testing.
- Scalability shall not be considered verified
  without supporting evidence.

### 8.8 Availability and Recoverability

- Deployment and recovery procedures shall be documented.
- Failed deployments shall have a recovery strategy.
- Availability, recovery time, and recovery point
  objectives remain pending refinement.

---

## 9. External Interface Requirements

### 9.1 Teacher Interface

The teacher interface shall provide access to:

- Inicio.
- Mis cursos.
- Practicar para aprender.
- Evaluaciones.
- Análisis de resultados.
- Configuración.
- Cerrar sesión.

Detailed requirements are specified in EP-04 and
the corresponding functional epics.

### 9.2 Student Interface

The student interface shall provide access to:

- Inicio.
- Mi trayectoria.
- Practicar para aprender.
- Mis evaluaciones.
- Mi progreso.
- Cerrar sesión.

Students shall only access authorized learning
activities, assessments, and personal evidence.

### 9.3 Software Interfaces

The proposed technological baseline includes:

- Next.js.
- React.
- TypeScript.
- PostgreSQL.
- Prisma ORM.
- Auth.js.

Detailed integration contracts shall be established
during system architecture and technical design.

### 9.4 Artificial Intelligence Interfaces

- AI integrations shall operate through controlled
  server-side interfaces.
- AI-generated content shall be validated before use.
- AI failures shall not prevent access to essential
  mathematical learning functions.
- AI providers and model configurations remain
  subject to technical evaluation.

### 9.5 Printed Assessment Interfaces

The system shall support printable assessments,
answer sheets, QR identification, and the processing
of scanned or photographed answer sheets.

Detailed requirements are specified in EP-10 and EP-11.

### 9.6 Communication Interfaces

- Production communication shall use HTTPS.
- API requests shall be validated and authorized.
- Errors shall be communicated without exposing
  sensitive internal implementation details.

---

## 10. Data Requirements

### 10.1 Identity and Authorization Data

- Users.
- Roles.
- Teacher profiles.
- Authentication and session information.
- Authorization relationships.

### 10.2 Curricular Data

- Grade levels.
- Mathematical strands.
- Curriculum versions.
- Learning Objectives.
- Assessment indicators.
- Mathematical skills.
- Cognitive processes.
- SIMCE-style classifications.

### 10.3 Course Management Data

- Educational institutions.
- Academic years.
- Courses.
- Teacher-course relationships.
- Student enrollments.
- Learning activity assignments.
- Assessment assignments.

### 10.4 Mathematical Learning Data

- Mathematical resource definitions.
- Resource configurations and versions.
- Learning activities.
- Learning trajectories.
- Student attempts.
- Mathematical responses.
- Feedback and assistance evidence.
- Saved activity progress.

### 10.5 Assessment Data

- Assessment definitions and types.
- Assessment specifications.
- Questions and question versions.
- Assessment versions.
- Student responses.
- Answer sheet identifiers.
- Correction records.
- Teacher validation records.
- Published results.

### 10.6 Learning Analytics Data

- Learning Objective achievement.
- Mathematical skill achievement.
- Cognitive process achievement.
- Learning evolution.
- Reinforcement requirements.
- Assessment weighting policies.

### 10.7 Data Integrity

- Entities shall have stable identifiers.
- Relationships shall enforce referential integrity.
- Historical evidence shall remain interpretable
  after curricular or assessment changes.
- Missing evidence shall not be represented
  automatically as zero achievement.

### 10.8 Data Migration

Migration from MongoDB to PostgreSQL shall include
inventory, mapping, backup, verification, and
a recovery strategy.

The migration shall not be considered complete
until the required verification has been performed.

### 10.9 Data Governance

Retention periods, deletion procedures, audit
requirements, and institutional privacy policies
remain subject to refinement.

---

## 11. Mathematical and Pedagogical Requirements

### 11.1 Curricular Alignment

Learning activities and assessments shall be
associated with the applicable Chilean mathematics
curriculum, Learning Objectives, and indicators.

### 11.2 Mathematical Skills

The system shall distinguish four mathematical skills:

1. Representar.
2. Modelar.
3. Resolver problemas.
4. Argumentar y comunicar.

These skills shall not be treated as equivalent
to cognitive processes.

### 11.3 Cognitive Processes

The platform's proposed operational classification
uses five cognitive processes:

1. Comprender.
2. Aplicar.
3. Analizar.
4. Evaluar.
5. Crear.

Remembering (Recordar) may be discussed as part of
the theoretical taxonomy but is excluded from the
platform's operational classification.

Consistency with EP-03 shall be verified before
the requirements baseline is approved.

### 11.4 Concrete-Pictorial-Abstract Approach

Mathematical resources shall support transitions
between concrete-like digital, pictorial, and
abstract representations where pedagogically appropriate.

### 11.5 Progressive Learning Trajectories

Learning activities shall support progressive
development of mathematical understanding,
rather than isolated exercise completion.

### 11.6 Interactive Learning

The system shall support mathematical exploration,
manipulation, representation, construction,
problem solving, and reasoning.

### 11.7 Mathematical Validity

- Mathematical equivalence shall be recognized
  where applicable.
- Multiple valid solutions shall be supported
  when permitted by the mathematical task.
- Validation shall be based on mathematical
  relationships rather than superficial matching.

### 11.8 Practice and Assessment

- Learning practice shall remain distinct from
  formal assessment.
- Practice shall not automatically generate
  formal grades.
- Feedback and retry opportunities shall support
  the development of mathematical understanding.

### 11.9 Pedagogical Artificial Intelligence

AI assistance shall provide contextual guidance
and support mathematical reasoning without
unnecessarily revealing answers.

Teachers shall retain control over pedagogical
decisions requiring professional judgment.

### 11.10 Personalized Reinforcement

Reinforcement activities and printable guides
shall be derived from relevant unsuccessful
or incomplete learning evidence.

### 11.11 SIMCE-Style Classification

SIMCE-style classifications shall support
pedagogical analysis.

They shall not be represented as official student
achievement classifications without appropriate
validation and calibration.

---

## 12. Business Rules

### 12.1 Authorization

Users shall only perform operations permitted by
their role and applicable authorization relationships.

### 12.2 Course Context

Course-dependent teacher operations shall use
an authorized and explicitly selected course.

### 12.3 Learning Activity Assignment

Teachers shall be able to assign available
learning activities to an entire course or
selected students.

### 12.4 Practice Evidence

Practice attempts, feedback, assistance, and
completion shall remain distinguishable from
formal assessment evidence.

### 12.5 Assessment Types

The system shall distinguish:

- Diagnostic assessment.
- Formative assessment.
- Summative assessment.

Diagnostic assessment shall not automatically
contribute to formal grades.

### 12.6 Achievement Calculation

Achievement percentages shall be calculated
using applicable obtained and possible points.

Missing, pending, and unscored evidence shall
remain distinguishable from valid zero achievement.

### 12.7 Achievement Visualization

The current achievement visualization policy is:

- Red: below 60 percent.
- Yellow: from 60 through 80 percent.
- Green: above 80 percent.
- Gray: missing evidence.

Threshold comparisons shall use unrounded values.

Achievement alerts below 70 percent shall remain
distinct from the visualization color policy.

### 12.8 Assessment Weighting

Assessment weighting policies shall be defined
independently for each Learning Objective.

Applicable formative and summative weightings
shall total 100 percent.

Grade conversion and rounding policies require
explicit approval and verification.

### 12.9 Assessment Versions

Equivalent assessment versions shall remain
traceable to their canonical questions and
applicable correction rules.

### 12.10 Correction and Publication

Correction, teacher validation, and publication
shall remain distinguishable operations.

### 12.11 Reinforcement Eligibility

Reinforcement shall be based on relevant
attempted learning activities with unsuccessful
or incomplete evidence.

Unattempted activities shall not automatically
be classified as failed activities.

### 12.12 AI Governance

AI-generated recommendations shall not replace
teacher professional judgment or directly modify
formal results without authorized validation.

---

## 13. Constraints

### 13.1 Technological Constraints

The current architectural direction uses a
Next.js application with TypeScript and a
PostgreSQL persistence layer through Prisma ORM.

Implementation details remain subject to
architectural decisions and verification.

### 13.2 Curricular Constraints

The platform shall preserve the distinctions
between Learning Objectives, assessment indicators,
mathematical skills, and cognitive processes.

### 13.3 Language Constraints

- The primary educational interface is Spanish.
- Project and software engineering documentation
  is maintained in English.

### 13.4 Security Constraints

Production credentials, personal student data,
and sensitive configuration shall not be exposed
through source control or public documentation.

### 13.5 Operational Constraints

Infrastructure costs, hosting capacity, external
AI costs, and service availability shall be
evaluated before production commitments.

### 13.6 Development Constraints

Development shall follow the established project
management methodology, Definition of Ready,
Definition of Done, and requirements traceability
procedures.

---

## 14. Assumptions and Dependencies

### 14.1 Assumptions

- Teachers and students have access to compatible
  web-enabled devices.
- Essential online functions require connectivity.
- Curricular information can be maintained through
  controlled versioning.
- Teachers remain responsible for pedagogical
  decisions and formal assessment validation.

### 14.2 Architectural Dependencies

- Authentication depends on the identity and
  persistence architecture.
- Curricular functionality depends on controlled
  curricular data.
- Learning activities depend on reusable
  mathematical resources.
- Assignment depends on courses, authorization,
  and learning activity definitions.
- Assessment correction depends on versioned
  assessment definitions.
- Analytics depends on reliable learning and
  assessment evidence.

These relationships are a conceptual summary,
not a verified dependency graph.

### 14.3 External Dependencies

- Hosting and database infrastructure.
- Authentication libraries.
- AI service providers where applicable.
- Document generation and scanning technologies.
- GitHub and continuous integration services.

### 14.4 Pending Decisions

The following require further refinement:

- Production infrastructure and capacity targets.
- Quantitative performance requirements.
- Data retention and recovery objectives.
- Assessment grading and rounding policies.
- AI provider selection and assistance policies.
- OMR accuracy and validation thresholds.
- SIMCE-style classification validation.
- Detailed authorization and institutional policies.

---

## 15. Requirements Traceability

### 15.1 Traceability Model

Requirements shall remain traceable through
the following conceptual chain:

Epic -> User Story -> Requirement ->
Acceptance Criterion -> Test Case -> Evidence.

### 15.2 Requirements Identifiers

Existing identifiers shall be preserved.

New identifiers shall follow the conventions
established in Section 7.1 and the project
requirements traceability documentation.

### 15.3 Source Traceability

The Product Backlog is the source baseline
for the generated functional requirements.

The generation report provides User Story
references and preliminary test identifier counts.

### 15.4 Verification Traceability

Test evidence shall identify the applicable
requirement, test case, software version,
execution result, and relevant supporting evidence.

### 15.5 Traceability Limitations

Identifier counts do not establish complete
requirements coverage.

Detailed requirement-to-test mapping,
dependency analysis, and verification evidence
remain subject to refinement.

### 15.6 Requirements Change Control

Changes shall preserve traceability between
the Product Backlog, SRS, architecture,
implementation, and verification artifacts.

Reference:

- [Requirements Traceability](../project-management/requirements-traceability.md)

---

## 16. Verification and Validation

### 16.1 Verification Strategy

Verification shall determine whether the
software satisfies its specified requirements.

### 16.2 Validation Strategy

Validation shall determine whether the
software satisfies the actual educational
and operational needs of its intended users.

### 16.3 Shift-Left Testing

Verification activities shall begin during
requirements analysis and technical design.

Test planning shall not be deferred until
implementation is complete.

### 16.4 Testing Levels

The verification strategy includes:

- Unit testing.
- Integration testing.
- End-to-end testing.
- User acceptance testing.

### 16.5 Specialized Testing

The system shall include appropriate:

- Mathematical correctness testing.
- Security and authorization testing.
- Accessibility testing.
- Performance, load, and stress testing.
- Data migration testing.
- Backup and recovery testing.

### 16.6 Pedagogical Validation

Pedagogical validation shall evaluate:

- Curricular alignment.
- Mathematical correctness.
- Appropriateness of representations.
- Quality of mathematical feedback.
- Progressive development of skills.
- Assessment validity.
- Suitability of reinforcement recommendations.

### 16.7 Test Evidence

Planned test cases shall not be represented
as executed or passed tests.

Verification results shall be recorded
according to the project testing workflow.

### 16.8 Acceptance and Completion

User Stories shall satisfy the applicable
Definition of Done before being classified
as complete.

### 16.9 Current Refinement Status

The generation report identifies User Stories
in EP-15 and EP-16 requiring explicit
Acceptance Criteria refinement.

These warnings shall remain visible until
the corresponding requirements are refined.

References:

- [Definition of Ready](../project-management/definition-of-ready.md)
- [Definition of Done](../project-management/definition-of-done.md)

---

## 17. Glossary

| Term | Definition |
| --- | --- |
| AC | Acceptance Criterion. |
| API | Application Programming Interface. |
| AI | Artificial Intelligence. |
| Bloom | Taxonomy of cognitive processes. |
| CPA | Concrete-Pictorial-Abstract approach. |
| CI/CD | Continuous Integration and Continuous Delivery or Deployment. |
| DoD | Definition of Done. |
| DoR | Definition of Ready. |
| Epic | A major grouping of related requirements. |
| FR | Functional Requirement. |
| Learning Evidence | Recorded information about learning performance and interactions. |
| Learning Trajectory | Progressive organization of mathematical learning experiences. |
| Mastery | Demonstrated mathematical understanding, distinct from completion. |
| Mathematical Resource | Reusable interactive mathematical component. |
| NFR | Non-Functional Requirement. |
| OA | Objetivo de Aprendizaje, or Learning Objective. |
| OMR | Optical Mark Recognition. |
| ORM | Object-Relational Mapping. |
| RBAC | Role-Based Access Control. |
| Reinforcement | Additional learning support derived from identified needs. |
| SIMCE | Sistema de Medición de la Calidad de la Educación. |
| SRS | Software Requirements Specification. |
| TC | Test Case. |
| UAT | User Acceptance Testing. |
| US | User Story. |
| Validation | Evaluation of whether the product satisfies intended user needs. |
| Verification | Evaluation of whether specified requirements are satisfied. |
| WCAG | Web Content Accessibility Guidelines. |

---

**Document status:** Consolidated draft.

**Approval status:** Pending requirements review,
pedagogical validation, and baseline approval.
"""


def main():
    original = ORIGINAL.read_bytes()
    source = SOURCE.read_bytes()

    if not source.startswith(original):
        raise ValueError(
            "Original SRS prefix verification failed."
        )

    content = source.decode("utf-8")

    if re.search(r"^## 8\.", content, re.MULTILINE):
        raise ValueError(
            "Section 8 already exists in source."
        )

    if TARGET.exists():
        raise FileExistsError(TARGET)

    appendix_sections = re.findall(
        r"^## (\d+)\. ",
        APPENDIX,
        re.MULTILINE
    )

    if appendix_sections != [
        str(n) for n in range(8, 18)
    ]:
        raise ValueError(
            "Appendix section verification failed."
        )

    completed = content.rstrip() + "\n\n"
    completed += APPENDIX.strip() + "\n"

    with TARGET.open("x", encoding="utf-8") as file:
        file.write(completed)

    print("SRS consolidation completed.")
    print("New sections: 10")
    print("Total planned sections: 17")
    print("Original SRS prefix: VERIFIED")
    print("Source SHA256:")
    print(hashlib.sha256(source).hexdigest())
    print(f"Output: {TARGET.relative_to(ROOT)}")
    print("Previous documents preserved.")
    print("Approval status: PENDING")


if __name__ == "__main__":
    main()
