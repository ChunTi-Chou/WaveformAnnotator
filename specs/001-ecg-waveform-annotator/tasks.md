# Task List: ECG Waveform Annotator

**Purpose**: A detailed, ordered list of tasks to implement the feature.
**Feature Spec**: [specs/001-ecg-waveform-annotator/spec.md](specs/001-ecg-waveform-annotator/spec.md)
**Implementation Plan**: [specs/001-ecg-waveform-annotator/plan.md](specs/001-ecg-waveform-annotator/plan.md)

---

## Implementation Strategy

We will follow a phased, story-driven approach. Each phase is designed to deliver a verifiable piece of functionality, aligning with the user stories in `spec.md`.

1.  **Phase 1: Setup**: Establish the complete project structure for both backend and frontend, install dependencies, and confirm that both application servers can run.
2.  **Phase 2: Authentication & Core API**: Implement the authentication layer and the core API endpoints. This provides the foundation for all subsequent features.
3.  **Phase 3: User Story 1 (Upload & View)**: Implement the MVP feature of uploading and visualizing ECG data.
4.  **Phase 4: User Story 2 (Annotation)**: Add the primary annotation functionality.
5.  **Phase 5: User Story 3 (Export)**: Implement the data export feature.
6.  **Phase 6: Testing & Polish**: Write comprehensive tests and refine the user interface.

---

## Phase 1: Project Setup

*Goal: Initialize backend and frontend project structures, install dependencies, and ensure servers run.*
*Deliverable: A runnable backend server and a create-react-app frontend.*
*Verification: `uvicorn` runs without errors; `npm start` runs without errors.*

- [x] **T001**: Create backend directory structure.
- [x] **T002**: Create `backend/requirements.txt` and `backend/app/main.py`.
- [x] **T003**: Create empty `__init__.py` files for the backend.
- T004    | Initialize Frontend Project      | `frontend/` directory created with a Vite + React project.                  | ✅ Complete  | Navigate to `frontend/` and run `npm run dev`. The default Vite/React page should be visible in the browser.
- T005    | Create Frontend Directory Structure | `frontend/src/` contains `components/`, `pages/`, `services/`, `utils/`. | ✅ Complete  | `ls -R frontend/src/` to verify directory structure.

---

## Phase 2: Foundational - Authentication & Core API

*Goal: Implement a basic, session-based login system and core API structure.*
*Deliverable: Protected API endpoints and a functional login/logout flow.*
*Verification: User can log in via the API, receive a session cookie, and access a protected endpoint. Logging out invalidates the session.*

- [x] **T006**: [API] Implement `User` and `Session` models in `backend/app/models/`. | ✅ Complete
- [x] **T007**: [API] Implement session management in `backend/app/core/session.py`. | ✅ Complete
- [x] **T008**: [API] Implement authentication logic in `backend/app/core/security.py`. | ✅ Complete
- [x] **T009**: [API] Create authentication endpoints (`/login`, `/logout`, `/status`) in `backend/app/api/auth.py`. | ✅ Complete
- [x] **T010**: [Test] Write contract tests for authentication endpoints. | ✅ Complete
- [x] **T011**: [UI] Create `LoginPage.jsx` and a simple login form. | ✅ Complete
- [x] **T012**: [UI] Implement frontend authentication service in `frontend/src/services/auth.js` to call the API. | ✅ Complete
- [x] **T013**: [UI] Implement protected routing to gate access to the main application. | ✅ Complete

---

## Phase 3: User Story 1 - Upload & View Waveform

*Goal: Allow users to upload a data file and see it rendered as a waveform.*
*Deliverable: A page where a user can upload a `.txt` file and see a chart of the data.*
*Verification: Uploading `example.txt` displays a waveform correctly.*

- [x] **T014**: [API] Implement `ECGSignal` model in `backend/app/models/ecg_signal.py`. | ✅ Complete
- [x] **T015**: [API] Implement `.txt` file parsing service in `backend/app/services/ecg_parser.py`. | ✅ Complete
- [x] **T016**: [API] Create ECG data endpoints (`/upload`, `/current`, `/example`) in `backend/app/api/ecg.py`. | ✅ Complete
- [x] **T017**: [Test] Write contract tests for the ECG data endpoints. | ✅ Complete
- [x] **T018**: [UI] Create `FileUploader.jsx` component. | ✅ Complete
- [x] **T019**: [UI] Create `WaveformViewer.jsx` component using a charting library (e.g., Recharts). | ✅ Complete
- [x] **T020**: [UI] Create `AnnotatorPage.jsx` to orchestrate the uploader and viewer. | ✅ Complete
- [x] **T021**: [UI] Implement frontend logic to fetch example data and handle file uploads. | ✅ Complete
- [x] **T022**: [UI] Implement the "Sampling Rate" control. | ✅ Complete

---

## Phase 4: User Story 2 - Annotate Waveform

*Goal: Enable users to click on the chart to add and remove markers.*
*Deliverable: An interactive waveform where clicks create and remove visual markers.*
*Verification: Clicking the chart adds a marker. Clicking a marker removes it. Max 10 markers.*

- [ ] **T023**: [API] Implement `Annotation` model in `backend/app/models/annotation.py`.
- [ ] **T024**: [API] Create annotation CRUD endpoints in `backend/app/api/annotations.py`.
- [ ] **T025**: [Test] Write contract tests for annotation endpoints.
- [ ] **T026**: [UI] Enable click event handling on the `WaveformViewer.jsx` component.
- [ ] **T027**: [UI] Implement state management for annotations on `AnnotatorPage.jsx`.
- [ ] **T028**: [UI] Add logic to create/delete annotations via API calls.
- [ ] **T029**: [UI] Visually render markers on the waveform.
- [ ] **T030**: [UI] Enforce the 10-annotation limit on the client-side.

---

## Phase 5: User Story 3 - Export Annotations

*Goal: Allow users to download their annotations as a CSV file.*
*Deliverable: A working "Export" button.*
*Verification: Clicking "Export" downloads an `annotations.csv` file with the correct content.*

- [ ] **T031**: [API] Implement CSV export service in `backend/app/services/export.py`.
- [ ] **T032**: [API] Create the `/export` endpoint in `backend/app/api/annotations.py`.
- [ ] **T033**: [Test] Write a contract test for the export endpoint.
- [ ] **T034**: [UI] Create an `ExportButton.jsx` component.
- [ ] **T035**: [UI] Add the button to `AnnotatorPage.jsx` and trigger the download.

---

## Phase 6: Testing & Polish

*Goal: Ensure application quality through integration testing and UI refinement.*
*Deliverable: A stable, tested, and visually clean application.*
*Verification: All tests pass. The UI is responsive and free of visual bugs.*

- [ ] **T036**: [Test] Write integration tests for the full user workflows (e.g., `test_upload_annotate_export`).
- [ ] **T037**: [Test] Write frontend integration tests.
- [ ] **T038**: [UI] Apply CSS styling to all components for a clean and professional look.
- [ ] **T039**: [Docs] Write the final `README.md` files for both frontend and backend.
- [ ] **T040**: [Final] Final review, remove console logs, and confirm all requirements from `spec.md` are met.
