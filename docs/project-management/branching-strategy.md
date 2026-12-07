# Branching Strategy

## 1. Purpose

This document defines the Git branching strategy
for Trayectoria Matemática.

Its purpose is to protect stable application versions,
support incremental development, maintain requirements
traceability, and facilitate software verification,
integration, and deployment.

## 2. Version Control Platform

The project uses Git for distributed version control
and GitHub for remote repository management.

Repository:

https://github.com/Ivanov1979/trayectoria-matematica-next

GitHub Issues and GitHub Projects are used to connect
development activities with project requirements.

## 3. Branching Model

The project adopts a simplified GitFlow-inspired
branching strategy.

The proposed permanent branches are:

- main
- develop

Temporary branches are created for individual
development activities.

## 4. Main Branch

The main branch represents the stable and
release-ready version of the application.

Rules:

- Direct development should not occur on main.
- Changes should be integrated through pull requests.
- Required tests must pass before integration.
- Required reviews must be completed.
- Production releases should originate from main.
- Stable releases should be identified using Git tags.

## 5. Development Branch

The develop branch serves as the integration branch
for completed development activities.

Rules:

- Completed features are integrated into develop.
- Integration must occur through pull requests.
- Required automated checks must pass when configured.
- Integrated functionality must remain operational.
- Regression testing must be performed when applicable.
- Develop must not contain unresolved critical defects.

## 6. Feature Branches

Feature branches are used to implement individual
User Stories or clearly defined development tasks.

Naming convention:

feature/US-XX.XX-short-description

Examples:

- feature/US-01.01-nextjs-configuration
- feature/US-01.02-postgresql-database
- feature/US-01.03-prisma-orm
- feature/US-02.01-teacher-registration

Feature branches should originate from develop
and return to develop through pull requests.

Each feature branch should have a clearly defined scope.

## 7. Fix Branches

Fix branches are used to correct identified defects.

Naming convention:

fix/issue-number-short-description

Examples:

- fix/145-login-validation
- fix/146-database-connection

Each fix must be associated with the corresponding
GitHub Issue or documented defect.

Fix branches should originate from the branch
containing the affected functionality.

## 8. Hotfix Branches

Hotfix branches are used to resolve urgent defects
affecting a production release.

Naming convention:

hotfix/issue-number-short-description

Examples:

- hotfix/147-authentication-security
- hotfix/148-production-database-error

Hotfix branches should originate from main.

After verification and approval, the correction must
be integrated into main and subsequently synchronized
with develop.

## 9. Documentation Branches

Documentation branches are used for documentation
changes that do not require a functional feature branch.

Naming convention:

docs/short-description

Examples:

- docs/software-requirements
- docs/database-architecture
- docs/testing-strategy

Documentation directly related to a User Story may
be included in its corresponding feature branch.

## 10. Maintenance Branches

Maintenance branches are used for technical
configuration, automation, and maintenance activities.

Naming convention:

chore/short-description

Examples:

- chore/update-dependencies
- chore/configure-github-actions
- chore/improve-project-automation

## 11. Commit Message Convention

The project adopts a Conventional Commits-inspired
commit message format.

General structure:

type(scope): short description

The scope is optional.

Supported commit types:

- feat: New functionality.
- fix: Defect correction.
- docs: Documentation changes.
- test: Testing changes.
- refactor: Internal code restructuring.
- chore: Maintenance and configuration.
- perf: Performance improvements.
- ci: Continuous Integration changes.
- build: Build system changes.
- style: Code formatting changes.

Examples:

feat(auth): implement teacher registration

fix(database): prevent duplicate student records

docs(architecture): document PostgreSQL design

test(auth): add login integration tests

chore: automate GitHub Project field configuration

Commit messages should clearly describe the purpose
of the corresponding changes.

## 12. Requirements Traceability

Development branches, commits, and pull requests
should reference their corresponding requirements
when applicable.

Traceability information includes:

- Requirement ID.
- GitHub Issue number.
- Parent Epic.
- Related test cases.
- Related defects.

Example:

Requirement ID: US-01.02

Branch:

feature/US-01.02-postgresql-database

Commit:

feat(database): configure PostgreSQL connection

The corresponding pull request must reference
the related GitHub Issue.

## 13. Pull Request Requirements

Each pull request should include:

- Description of the implemented changes.
- Related Requirement ID.
- Related GitHub Issue.
- Acceptance criteria verification.
- Testing activities performed.
- Test results.
- Relevant screenshots when applicable.
- Database migration information when applicable.
- Security considerations when applicable.
- Known limitations.

Pull requests must be reviewed before integration.

During individual development, self-review must be
documented and must not be represented as independent
peer review.

## 14. Branch Integration Rules

Before integrating changes:

- [ ] The branch is synchronized with its target branch.
- [ ] Required acceptance criteria are satisfied.
- [ ] Applicable tests have passed.
- [ ] Required code reviews are completed.
- [ ] Merge conflicts have been resolved.
- [ ] Documentation is updated.
- [ ] Requirements traceability is maintained.
- [ ] No unresolved blocking defects remain.

Feature branches may be deleted after successful
integration when they are no longer needed.

## 15. Branch Protection

The project should configure appropriate protection
rules for main and develop when supported.

Proposed protection rules include:

- Require pull requests before merging.
- Require applicable CI status checks.
- Prevent unauthorized direct changes.
- Prevent force pushes.
- Prevent accidental branch deletion.
- Require review approval when independent reviewers
  are available.

Branch protection rules must be compatible with
the project's development capacity and GitHub plan.

## 16. Continuous Integration

Pull requests should trigger automated verification
through GitHub Actions when configured.

Applicable checks may include:

- Dependency installation.
- TypeScript type checking.
- Linting.
- Unit testing.
- Integration testing.
- Application build verification.
- Security checks.
- End-to-end testing.

Failed required checks must prevent integration.

## 17. Release Management

Stable application releases should use Semantic
Versioning when appropriate.

Version structure:

MAJOR.MINOR.PATCH

- MAJOR: Incompatible changes.
- MINOR: Backward-compatible functionality.
- PATCH: Backward-compatible defect corrections.

Examples:

- v0.1.0
- v0.2.0
- v1.0.0
- v1.0.1

Each release should document:

- Included functionality.
- Corrected defects.
- Database migrations.
- Known limitations.
- Testing results.
- Deployment requirements.

## 18. Existing Project Baseline

The project currently contains an existing development
branch named postgresql-architecture.

This branch contains the requirements baseline and
project configuration automation.

The existing branch must be reviewed before introducing
the permanent develop branch.

Existing branches and commit history must be preserved
until their contents and integration requirements have
been evaluated.

The transition to the proposed branching model must
be performed as a controlled configuration change.

## 19. Security and Configuration Management

The following information must not be committed:

- Passwords.
- API keys.
- Access tokens.
- Database credentials.
- Private encryption keys.
- Sensitive student information.
- Sensitive teacher information.
- Local environment files containing secrets.

Environment configuration templates may be
version-controlled when they contain no secrets.

## 20. Continuous Improvement

The branching strategy will be evaluated during
Sprint Retrospectives.

Improvements may be introduced based on:

- Integration difficulties.
- Merge conflicts.
- Deployment failures.
- Development bottlenecks.
- Testing results.
- Security requirements.
- Team capacity.
- Lessons learned during development.