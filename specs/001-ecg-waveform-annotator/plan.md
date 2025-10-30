# Implementation Plan: ECG Waveform Annotator

**Branch**: `001-ecg-waveform-annotator` | **Date**: 2025-10-28 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-ecg-waveform-annotator/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

A web-based ECG waveform annotation tool that allows medical researchers to upload time-series ECG data (.txt files), visualize waveforms with adjustable sampling rates, add/remove up to 10 time-based annotation markers via click interactions, and export annotations as CSV. The application features a simple authentication system (admin/admin) and provides example data with format visualization to guide users before their first upload. Technical approach uses Python backend (FastAPI) with React frontend for interactive visualization and <200ms feedback responsiveness.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: 
- Backend: FastAPI 0.104+, Pydantic 2.5+, uvicorn
- Frontend: React 18+, Recharts/D3.js (for waveform visualization), Axios
- Testing: pytest, pytest-asyncio, React Testing Library, MSW (Mock Service Worker)

**Storage**: In-memory session storage (no persistent database required for MVP)  
**Testing**: pytest for backend, React Testing Library + Jest for frontend  
**Target Platform**: Web browsers (Chrome, Firefox, Safari, Edge - latest 2 versions), Linux/macOS server  
**Project Type**: Web application (separate frontend + backend)  
**Performance Goals**: 
- Render 10,000 data points in <2 seconds
- Interactive feedback <200ms for annotations
- File upload and parsing <1 second for typical ECG files (<100KB)

**Constraints**: 
- <200ms p95 latency for annotation interactions
- Support files up to 10MB (approximately 1M data points)
- Maximum 10 concurrent annotations per session
- Desktop-first responsive design (mobile support optional for MVP)

**Scale/Scope**: 
- Single-user sessions (no concurrent multi-user editing)
- Expected 10-50 concurrent users
- File size limit: 10MB
- Session-based data (cleared on logout/browser close)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Initial Check (Pre-Phase 0): ✅ PASSED

- ✅ **Interactive User Experience**: Target <200ms feedback for all interactions
- ✅ **API-First Backend**: FastAPI with auto-generated OpenAPI documentation
- ✅ **Component-Based Frontend**: React 18+ with modular components
- ✅ **Essential Testing**: Contract + integration + validation unit tests planned
- ✅ **Data Validation**: Client & server-side validation for all user inputs

### Post-Phase 1 Design Check: ✅ PASSED

**Principle 1: Interactive User Experience**
- ✅ Recharts provides efficient rendering for 10K+ points in <2s
- ✅ Optimistic UI updates ensure <200ms feedback for annotations
- ✅ Clear visual states: hover on waveform, active markers, disabled add when limit reached
- ✅ Responsive design for desktop browsers

**Principle 2: API-First Backend**
- ✅ Complete OpenAPI 3.0.3 specification in contracts/openapi.yml
- ✅ All endpoints versioned under /api/ prefix
- ✅ Consistent error response format with user-friendly messages
- ✅ FastAPI auto-generates interactive docs at /docs

**Principle 3: Component-Based Frontend**
- ✅ React 18+ component architecture defined
- ✅ Modular components: WaveformViewer, FileUploader, AnnotationMarker, etc.
- ✅ State management via React hooks (useState, useContext)
- ✅ Complex waveform rendering isolated in dedicated component

**Principle 4: Essential Testing**
- ✅ Contract tests defined for all 11 API endpoints
- ✅ Integration tests cover complete workflows (upload → view → annotate → export)
- ✅ Unit tests for data validation (parser, validator, export)
- ✅ Tests verify functional requirements, not implementation

**Principle 5: Data Validation**
- ✅ Client-side: File extension, size, sampling rate range validation
- ✅ Server-side: MIME type, content parsing, constraint validation
- ✅ User-friendly errors: "File must be .txt format" not "MIME type error"
- ✅ Invalid data never corrupts state (validation before storage)

**Compliance Status**: All 5 principles satisfied. No violations to justify.

## Project Structure

### Documentation (this feature)

```text
specs/001-ecg-waveform-annotator/
├── plan.md              # ✅ This file (/speckit.plan command output)
├── spec.md              # ✅ Feature specification
├── research.md          # ✅ Phase 0 output (technology decisions)
├── data-model.md        # ✅ Phase 1 output (entity definitions)
├── quickstart.md        # ✅ Phase 1 output (setup guide)
├── contracts/           # ✅ Phase 1 output
│   └── openapi.yml      # ✅ Complete API specification
├── checklists/
│   └── requirements.md  # ✅ Specification quality validation
└── tasks.md             # ⏳ Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py          # Authentication endpoints
│   │   ├── ecg.py           # ECG data upload and retrieval
│   │   └── annotations.py   # Annotation CRUD endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py        # Configuration settings
│   │   ├── security.py      # Authentication logic
│   │   └── session.py       # Session management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── ecg_signal.py    # ECG data models
│   │   ├── annotation.py    # Annotation models
│   │   └── user.py          # User models
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ecg_parser.py    # Parse .txt files
│   │   ├── validator.py     # Data validation
│   │   └── export.py        # CSV export generation
│   └── static/
│       └── example.txt      # Example ECG data file
├── tests/
│   ├── contract/
│   │   ├── test_auth_api.py
│   │   ├── test_ecg_api.py
│   │   └── test_annotations_api.py
│   ├── integration/
│   │   ├── test_upload_workflow.py
│   │   ├── test_annotation_workflow.py
│   │   └── test_export_workflow.py
│   └── unit/
│       ├── test_ecg_parser.py
│       ├── test_validator.py
│       └── test_export.py
├── requirements.txt
└── README.md

frontend/
├── public/
│   ├── index.html
│   └── favicon.ico
├── src/
│   ├── components/
│   │   ├── Login.jsx         # Login form
│   │   ├── WaveformViewer.jsx # Main waveform visualization
│   │   ├── FileUploader.jsx  # File upload component
│   │   ├── SamplingRateControl.jsx # Sampling rate input
│   │   ├── AnnotationMarker.jsx    # Individual annotation marker
│   │   ├── ExampleDataViewer.jsx   # Example data display
│   │   └── ExportButton.jsx  # Export annotations button
│   ├── pages/
│   │   ├── LoginPage.jsx     # Login page
│   │   └── AnnotatorPage.jsx # Main annotation interface
│   ├── services/
│   │   ├── api.js            # API client (axios)
│   │   ├── auth.js           # Authentication service
│   │   └── storage.js        # Local storage helper
│   ├── utils/
│   │   ├── validation.js     # Client-side validation
│   │   └── formatters.js     # Data formatting utilities
│   ├── App.jsx               # Main app component
│   ├── index.js              # Entry point
│   └── App.css               # Global styles
├── tests/
│   ├── components/
│   │   ├── WaveformViewer.test.jsx
│   │   ├── FileUploader.test.jsx
│   │   └── AnnotationMarker.test.jsx
│   └── integration/
│       └── annotation-workflow.test.jsx
├── package.json
└── README.md
```

**Structure Decision**: Web application with separate backend and frontend. Python backend chosen per user preference for ease of review. FastAPI provides automatic OpenAPI documentation and excellent async performance for file uploads. React frontend enables component-based UI with efficient re-rendering for interactive waveform updates (<200ms feedback). Separation allows independent development and testing of API contracts.

---

## Phase Summary

### ✅ Phase 0: Research Completed

**Artifacts Generated:**
- `research.md`: Technology decisions, best practices, security considerations

**Key Decisions:**
- Backend: FastAPI (Python 3.11+)
- Frontend: React 18+ with Recharts
- Storage: In-memory session-based
- Authentication: Simple session cookies
- Testing: pytest + React Testing Library

### ✅ Phase 1: Design Completed

**Artifacts Generated:**
- `data-model.md`: 4 core entities (User, ECGSignal, Annotation, Session)
- `contracts/openapi.yml`: Complete API specification (11 endpoints)
- `quickstart.md`: Development setup and validation guide

**Key Deliverables:**
- Data validation rules (client + server)
- State transition diagrams
- API error response formats
- CSV export specification
- Pydantic model definitions
- React state interface definitions

### ✅ Constitution Re-Check: PASSED

All 5 principles verified post-design. No violations. Ready for implementation.

---

## Next Steps

### For Implementation (/speckit.tasks):

1. Run `/speckit.tasks` to generate tasks.md
2. Tasks will be organized by user story (P1, P2, P3)
3. Each story independently implementable and testable

### For Development:

1. Set up backend structure per plan
2. Set up frontend structure per plan
3. Follow quickstart.md for local development
4. Reference data-model.md for entity implementation
5. Reference contracts/openapi.yml for API implementation
6. Run validation checklist from quickstart.md

### Success Criteria (from spec.md):

- ✅ SC-001: Upload + view + annotate in <60s
- ✅ SC-002: 95% export success rate
- ✅ SC-003: Render 10K points in <2s
- ✅ SC-004: Visual feedback <200ms

All criteria achievable with chosen architecture.
