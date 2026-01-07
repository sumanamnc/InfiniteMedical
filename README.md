## GitFlow Branching Strategy

This repository follows the **GitFlow** branching model to ensure a stable and controlled development process.

### Main Branches
- **main**
  - Contains production-ready code
  - Always stable and deployable
- **develop**
  - Integration branch for completed features
  - Base branch for feature development

### Supporting Branches

#### Feature Branches
- Naming: `feature/<feature-name>`
- Created from: `develop`
- Merged into: `develop`
- Purpose: Develop new features or enhancements

Example:

feature/login
feature/api-integration

#### Release Branches
- Naming: `release/<version>`
- Created from: `develop`
- Merged into: `main` and `develop`
- Purpose: Final testing, bug fixes, and version preparation

Example:

release/v1.0.0

#### Hotfix Branches
- Naming: `hotfix/<issue-name>`
- Created from: `main`
- Merged into: `main` and `develop`
- Purpose: Critical production bug fixes

Example:
hotfix/payment-crash

### Development Flow
1. Create feature branch from `develop`
2. Merge feature into `develop` via Pull Request
3. Create release branch from `develop`
4. Merge release into `main`
5. Apply hotfixes directly from `main` when needed
