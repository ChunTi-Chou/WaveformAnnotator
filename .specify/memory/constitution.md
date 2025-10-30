<!--
SYNC IMPACT REPORT
- Version change: 1.0.1 → 1.1.0
- List of modified principles:
  - Principle 1: "User-Centric Design" → "Interactive User Experience" (refocused for web interactivity)
  - Principle 2: "Robust Backend" → "API-First Backend" (clarified for web app context)
  - Principle 3: "Component-Based Frontend" → refined requirements for web-based applications
  - Principle 4: "Comprehensive Testing" → "Essential Testing" (streamlined to minimum requirements)
  - Principle 5: "CI/CD and DevOps" → removed (not minimum requirement, moved to optional best practices)
- Added sections:
  - Principle 5: "Data Validation" (new minimum requirement for web apps)
- Removed sections:
  - CI/CD principle (moved to best practices, not minimum for small web apps)
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md (updated constitution check references)
  - ✅ .specify/templates/spec-template.md (aligned with streamlined principles)
  - ✅ .specify/templates/tasks-template.md (updated to reflect minimum testing requirements)
- Follow-up TODOs: None
-->

# Constitution for ECG Waveform Annotator

> This constitution outlines the core principles and governance for the ECG Waveform Annotator project. All contributors and stakeholders must adhere to this document.

**Version**: `1.1.0`
**Ratification Date**: `2025-10-27`
**Last Amended**: `2025-10-28`

---

## 1. Principles

The following principles are the foundational, non-negotiable rules that guide our development process, architecture, and decision-making for this interactive web-based application.

### Principle 1: Interactive User Experience

- **Rule**: The application MUST provide immediate visual feedback for all user interactions (target: <200ms). The interface must be intuitive, responsive across desktop browsers, and accessible to users with basic technical knowledge. All interactive elements must have clear visual states (hover, active, disabled).
- **Rationale**: For an interactive annotation tool, responsive feedback is critical to user trust and efficiency. Medical researchers need confidence that their actions (marking, removing annotations) are registered accurately.

### Principle 2: API-First Backend

- **Rule**: Backend services MUST expose clear, versioned APIs with proper error handling and validation. All endpoints must return consistent error responses with appropriate HTTP status codes. API contracts must be documented using OpenAPI specification.
- **Rationale**: An API-first approach ensures the frontend and backend can evolve independently, facilitates testing, and provides clear boundaries between concerns. For a web application, this enables potential future integrations or alternative clients.

### Principle 3: Component-Based Frontend

- **Rule**: The frontend MUST be built using a modern component-based framework (React, Vue, Svelte, or Angular). UI components must be modular and reusable. State management must be explicit and predictable (context API, props, or lightweight state library). Complex UI interactions (waveform rendering, annotations) must be isolated in dedicated components.
- **Rationale**: Component-based architecture enables parallel development, simplifies testing of UI logic, and makes it easier to extend the application with new features. For the ECG annotator, separating the waveform renderer from annotation controls ensures maintainability.

### Principle 4: Essential Testing

- **Rule**: The application MUST have tests covering critical user paths and data validation. At minimum: (1) Contract tests for all API endpoints, (2) Integration tests for complete user workflows (upload → view → annotate → export), and (3) Unit tests for data validation and parsing logic. Testing must verify functional requirements, not implementation details.
- **Rationale**: Focused testing on critical paths ensures the application works correctly for end users without over-investing in test infrastructure for a small project. Contract tests ensure frontend-backend compatibility. Integration tests validate complete user journeys.

### Principle 5: Data Validation

- **Rule**: All user inputs MUST be validated on both client and server sides. File uploads must validate format, size, and content. Numerical inputs (sampling rate, annotations) must validate range and type. Error messages must be user-friendly and actionable. Invalid data must never corrupt application state.
- **Rationale**: Web applications are vulnerable to invalid or malicious input. For a medical annotation tool, data integrity is paramount—corrupted ECG data or annotations could lead to incorrect analysis. Client-side validation provides immediate feedback; server-side validation ensures security.

## 2. Governance

### Amendment Process

Amendments to this constitution require a formal proposal and review process. A proposal must be submitted as a pull request, which must be approved by at least two-thirds of the core development team.

### Versioning

This constitution follows Semantic Versioning 2.0.0:
- **MAJOR** version change for backward-incompatible changes (e.g., removing a principle).
- **MINOR** version change for adding new principles or significant, backward-compatible modifications.
- **PATCH** version change for clarifications, typo fixes, and other non-functional updates.

### Compliance

All project artifacts, including specifications, plans, and code, must align with the principles outlined in this constitution. Regular reviews will be conducted to ensure compliance.

---

## 3. Best Practices (Optional)

The following practices are recommended but not required for minimum viability:

- **Continuous Integration**: Automated testing on commits
- **Code Coverage Metrics**: Tracking test coverage percentages
- **Performance Monitoring**: Client-side performance tracking
- **Accessibility Standards**: WCAG 2.1 AA compliance beyond basic requirements
- **Infrastructure as Code**: Automated deployment configurations

