## Objective

Design and implement a structured curricular architecture aligned with the Chilean mathematics curriculum, establishing relationships between learning objectives, assessment indicators, mathematical skills, cognitive processes and progressive learning trajectories.

## Business Value

Ensure that every learning activity and assessment has a clear pedagogical purpose, enabling teachers to monitor student achievement and students to progressively develop mathematical understanding.

## Pedagogical Foundations

- Chilean National Curriculum (MINEDUC).
- Learning Objectives (Objetivos de Aprendizaje - OA).
- Assessment Indicators (Indicadores de Evaluación).
- Mathematical Skills (Habilidades Matemáticas).
- Revised Bloom's Taxonomy.
- Progressive Learning Trajectories.
- Concrete-Pictorial-Abstract approach.
- SIMCE-aligned assessment descriptors where applicable.

## Scope

- Organize curricular information by grade level.
- Organize learning objectives by mathematical strand.
- Associate assessment indicators with learning objectives.
- Classify activities according to mathematical skills.
- Classify activities according to cognitive processes.
- Design progressive learning trajectories.
- Establish curricular relationships between learning activities and assessments.
- Classify SIMCE-style assessment questions.
- Maintain curricular traceability.
- Support future curriculum updates.

## User Stories

- [ ] US-03.01 - Learning Objectives by Grade and Strand
- [ ] US-03.02 - Assessment Indicators
- [ ] US-03.03 - Mathematical Skills
- [ ] US-03.04 - Bloom's Taxonomy
- [ ] US-03.05 - Progressive Learning Trajectories
- [ ] US-03.06 - SIMCE-Style Question Classification

## Architectural Requirements

- Separate curricular information from application logic.
- Separate curricular definitions from student learning records.
- Support reusable mathematical learning activities.
- Support relationships between learning objectives and assessment indicators.
- Support multiple mathematical skills and cognitive processes where appropriate.
- Maintain curricular source references.
- Support curriculum versioning.
- Preserve historical learning evidence when curricular definitions change.
- Maintain traceability between curricular requirements, activities, assessments and learning evidence.

## Pedagogical Requirements

- Learning activities must have an explicit curricular purpose.
- Learning trajectories must progressively develop mathematical understanding.
- Activities must support meaningful mathematical interactions.
- Activities must provide opportunities to develop mathematical skills.
- Learning activities must support practice without formal grades.
- Students must receive appropriate feedback.
- Assessment questions must be aligned with their intended learning objectives.
- Learning evidence must support pedagogical decision-making.
- Practice evidence and formal assessment results must remain distinguishable.
- SIMCE-style classifications must not be presented as official student achievement classifications.

## Dependencies

- EP-01 - System Architecture
- EP-02 - Authentication and Authorization

## Related Epics

- EP-06 - Course Management
- EP-07 - Interactive Mathematical Resources
- EP-08 - Learning Activity Engine
- EP-09 - Practicar para aprender
- EP-10 - Assessment Management
- EP-12 - Learning Analytics
- EP-13 - Pedagogical AI
- EP-14 - Personalized Reinforcement
- EP-15 - Software Quality and Testing

## Definition of Done

- [ ] Curricular data model documented.
- [ ] Official curricular sources identified.
- [ ] Learning objectives organized by grade and strand.
- [ ] Assessment indicators associated with learning objectives.
- [ ] Mathematical skills defined.
- [ ] Bloom's cognitive processes defined.
- [ ] Learning trajectory structure implemented.
- [ ] SIMCE-style classification methodology documented.
- [ ] Curricular relationships validated.
- [ ] Entity Relationship Diagram completed.
- [ ] UML diagrams completed.
- [ ] Requirements traceability matrix completed.
- [ ] Pedagogical validation completed.
- [ ] Unit tests passed.
- [ ] Integration tests passed.
- [ ] Documentation completed.
- [ ] Code reviewed.
