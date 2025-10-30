# Research: ECG Waveform Annotator

**Feature**: ECG Waveform Annotator  
**Date**: 2025-10-28  
**Phase**: 0 - Technology Selection & Best Practices

## Technology Decisions

### 1. Backend Framework: FastAPI (Python 3.11+)

**Decision**: Use FastAPI for the backend API server

**Rationale**:
- **User Preference**: User requested Python for ease of review
- **Performance**: FastAPI provides async support, crucial for file upload handling and concurrent requests
- **Auto-Documentation**: Generates OpenAPI specification automatically (Constitution Principle 2: API-First)
- **Type Safety**: Pydantic integration provides runtime validation (Constitution Principle 5: Data Validation)
- **Lightweight**: Suitable for small-to-medium scale web applications (10-50 concurrent users)
- **Developer Experience**: Clean API design, excellent documentation, active community

**Alternatives Considered**:
- **Flask**: More mature but lacks async support and automatic OpenAPI generation
- **Django**: Over-engineered for this use case; includes ORM and admin interface we don't need
- **Node.js (Express)**: Would require JavaScript/TypeScript, conflicting with user's Python preference

### 2. Frontend Framework: React 18+

**Decision**: Use React for the interactive frontend

**Rationale**:
- **Component-Based**: Aligns with Constitution Principle 3 (Component-Based Frontend)
- **Performance**: Virtual DOM enables efficient re-rendering for <200ms feedback (Principle 1)
- **Rich Ecosystem**: Extensive charting libraries for waveform visualization
- **State Management**: Built-in hooks (useState, useContext) sufficient for this scope
- **Industry Standard**: Large community, extensive documentation, proven for data visualization apps

**Alternatives Considered**:
- **Vue 3**: Simpler learning curve but smaller ecosystem for scientific visualization
- **Svelte**: Better raw performance but less mature charting libraries
- **Vanilla JavaScript**: Would require building component abstraction from scratch

### 3. Waveform Visualization Library: Recharts

**Decision**: Use Recharts as primary library with fallback to D3.js utilities for custom interactions

**Rationale**:
- **React Integration**: Built specifically for React, uses declarative components
- **Performance**: Can handle 10,000+ data points efficiently with built-in optimizations
- **Interactivity**: Supports click events and custom tooltips needed for annotations
- **Accessibility**: Better default accessibility than pure D3.js
- **Simplicity**: Faster development than building D3 visualizations from scratch
- **Responsive**: Automatic chart resizing for different screen sizes

**Alternatives Considered**:
- **Chart.js (react-chartjs-2)**: Good performance but less flexible for custom annotation interactions
- **D3.js directly**: More flexible but steeper learning curve, more code to maintain
- **Plotly.js**: Powerful but heavier bundle size, overkill for this use case

**Why Recharts over Chart.js**:
- Recharts is more React-idiomatic (components vs. imperative API)
- Better support for custom overlays (needed for annotation markers)
- Easier to integrate click coordinates with data points
- More maintainable code for React developers

### 4. Authentication Strategy: Session-Based (In-Memory)

**Decision**: Simple session-based authentication with in-memory storage

**Rationale**:
- **Simplicity**: Hardcoded admin/admin credential as requested by user
- **No Persistence Needed**: No user management, password reset, or registration required
- **Session Scope**: Data cleared on logout fits the use case (temporary annotation sessions)
- **Security Sufficient**: For internal/demo tool with single hardcoded user
- **Fast Implementation**: Minimal code, no database setup

**Implementation Details**:
- FastAPI session middleware
- HTTPOnly cookies for session token
- Session timeout after 30 minutes inactivity
- Secure flag in production (HTTPS only)

**Alternatives Considered**:
- **JWT**: Overkill for single hardcoded user, adds complexity
- **OAuth2**: Inappropriate for simple admin/admin authentication
- **Database-backed sessions**: Unnecessary persistence overhead

### 5. Data Storage: In-Memory (Python dictionaries)

**Decision**: Store ECG data and annotations in-memory during user session

**Rationale**:
- **Session-Based Workflow**: Users upload, annotate, export in one session
- **No Persistence Requirement**: Spec doesn't require saving annotations long-term
- **Simplicity**: No database setup, migrations, or ORM complexity
- **Performance**: Fastest read/write for annotation updates (<200ms requirement)
- **Stateless Sessions**: Each user gets isolated session storage
- **User Request**: Login page and example data imply session-based workflow

**Structure**:
```python
sessions = {
    "session_id_123": {
        "user": "admin",
        "ecg_data": [0.05, 0.12, ...],
        "sampling_rate": 250,
        "annotations": [{"id": 1, "timestamp": 1.5}, ...],
        "created_at": datetime,
        "last_access": datetime
    }
}
```

**Alternatives Considered**:
- **SQLite**: Would enable persistence but adds complexity for no clear user benefit
- **Redis**: Overkill for single-server deployment with 10-50 users
- **PostgreSQL**: Enterprise-grade solution inappropriate for MVP scope

### 6. Example Data Implementation

**Decision**: Provide bundled example.txt with inline format explanation and pre-visualized waveform

**Rationale**:
- **User Request**: "provide example file and visualize the format as well as the waveform"
- **Onboarding**: First-time users see expected format before uploading own data
- **Validation**: Example file serves as reference implementation for parser
- **Documentation**: Shows one-number-per-line format visually
- **Login Page Integration**: Display example on login page as requested

**Example File Contents** (backend/app/static/example.txt):
```
# ECG Example Data - Sampling Rate: 250 Hz
# Format: One numeric value per line (millivolt amplitude)
# This represents approximately 4 seconds of ECG data
0.05
0.08
0.12
0.18
0.25
0.30
0.35
0.38
0.40
... (1000 sample points representing a typical ECG waveform with clear P-QRS-T complexes)
```

**Visualization Strategy**:
- Display example on login page with two panels:
  1. Raw text format (first 20 lines with "..." indicator)
  2. Rendered waveform showing the complete signal
- Include "Load Example" button to use it directly after login
- API endpoint: GET /api/ecg/example returns the example data

### 7. File Upload Handling: Streaming with Size Limits

**Decision**: Stream file uploads with 10MB limit, validate during upload

**Rationale**:
- **Memory Efficiency**: Streaming prevents loading entire file into memory at once
- **Early Validation**: Can reject invalid files before complete upload (Principle 5)
- **Size Limit**: 10MB cap (≈1M data points) prevents abuse and memory exhaustion
- **User Feedback**: Progress indication possible with streaming approach

**Best Practices Applied**:
- MIME type validation (.txt only)
- Content validation (numeric values only, lines skipping comments with #)
- Timeout limits (30s max upload time)
- Error messages specify exact issue (Principle 5: user-friendly errors)
- Support for comment lines (starting with #) in uploaded files

## Performance Optimization Strategies

### Waveform Rendering (10K points in <2s)

**Strategies**:
1. **Data Downsampling**: For display, downsample to ~2000-3000 visible points using Largest Triangle Three Buckets (LTTB) algorithm
2. **Memoization**: React.memo() for WaveformViewer and annotation markers to prevent unnecessary re-renders
3. **Virtualization**: Recharts handles viewport optimization internally
4. **Lazy Loading**: Load example data only when "Show Example" is clicked

### Annotation Interaction (<200ms feedback)

**Strategies**:
1. **Optimistic UI Updates**: Update UI immediately, sync to backend asynchronously
2. **Debouncing**: Debounce rapid clicks (100ms) to prevent double-annotations
3. **Local State First**: Store annotations in React state, persist to backend on change
4. **Event Delegation**: Recharts handles click events efficiently

### File Upload (<1s for typical files)

**Strategies**:
1. **Client-Side Pre-validation**: Check file extension and size before upload
2. **Streaming Parser**: Parse as data arrives using FastAPI's streaming request body
3. **Progress Feedback**: Show upload percentage to maintain user engagement
4. **Async Processing**: Use FastAPI's async endpoints for non-blocking upload handling

## Security Considerations

### Input Validation (Principle 5: Data Validation)

**Client-Side**:
- File extension check (.txt only)
- File size limit (10MB)
- Sampling rate range (1-10000 Hz)
- Immediate user feedback for invalid inputs

**Server-Side**:
- MIME type verification
- Content validation (numeric values only, skip comments)
- Line-by-line parsing with error collection
- Sampling rate range validation (1-10000 Hz)
- Annotation timestamp validation (within signal bounds)
- Maximum annotation count (10)

**Defense in Depth**: Both layers required per constitution

### Authentication Security

**Mitigations**:
- HTTPOnly cookies (prevent XSS)
- Secure flag in production (HTTPS only)
- Session timeout after 30 minutes inactivity
- No session fixation (new session ID on login)
- CORS configuration (whitelist frontend origin)

**Accepted Risks**:
- Hardcoded credentials acceptable for internal demo tool
- No rate limiting needed for single-user scenario
- No CSRF protection needed (proper REST API, not form-based)

### File Upload Security

**Mitigations**:
- Size limits prevent memory exhaustion (10MB hard limit)
- Content validation prevents code injection
- No file execution (parse only)
- Temporary in-memory storage (no disk writes)
- Comment line handling (skip lines starting with #)

## API Design Patterns

### RESTful Endpoints

**Pattern**: Resource-oriented URLs with standard HTTP verbs

```
POST   /api/auth/login          # Authenticate user (admin/admin)
POST   /api/auth/logout         # End session
GET    /api/auth/status         # Check authentication status
GET    /api/ecg/example         # Get example data with metadata
POST   /api/ecg/upload          # Upload ECG file
GET    /api/ecg/current         # Get current session data
PUT    /api/ecg/sampling-rate   # Update sampling rate
POST   /api/annotations         # Create annotation
DELETE /api/annotations/{id}    # Remove annotation
GET    /api/annotations         # List all annotations
GET    /api/annotations/export  # Download CSV
```

**Best Practices**:
- Noun-based resources (not verbs)
- Consistent response structure (JSON)
- HTTP status codes: 200 (OK), 201 (Created), 400 (Bad Request), 401 (Unauthorized), 413 (Payload Too Large)
- OpenAPI documentation auto-generated by FastAPI
- CORS headers for frontend-backend communication

### Error Response Format

**Standard Structure**:
```json
{
  "error": {
    "code": "INVALID_FILE_FORMAT",
    "message": "File must contain numeric values only",
    "details": {
      "line": 42,
      "value": "invalid_text"
    }
  }
}
```

**User-Friendly Messages** (Principle 5):
- "File must be .txt format" (not "Unsupported MIME type")
- "File too large (max 10MB)" (not "413 Payload Too Large")
- "Maximum 10 annotations reached" (not "Constraint violation")
- "Sampling rate must be between 1 and 10000 Hz" (not "Validation error")

## Testing Strategy

### Contract Tests (pytest)

**Purpose**: Verify API endpoints match OpenAPI specification

**Coverage**:
- All endpoint routes exist
- Request/response schemas match specification
- HTTP status codes are correct
- Authentication requirements enforced

**Files**: tests/contract/test_*_api.py

### Integration Tests (pytest + TestClient)

**Purpose**: Verify complete user workflows

**Scenarios**:
1. Login → Upload → View → Logout
2. Login → Load Example → Annotate → Export
3. Login → Upload Invalid File → See Error
4. Annotate → Reach 10 Limit → See Warning

**Files**: tests/integration/test_*_workflow.py

### Unit Tests

**Backend** (pytest):
- ECG parser (valid files, invalid files, comments)
- Validator (sampling rate, file format, annotations)
- CSV export (format, content)

**Frontend** (React Testing Library):
- Component rendering
- Click handlers
- Form validation
- API error handling

**Files**: tests/unit/test_*.py, frontend/tests/components/*.test.jsx

## Development Environment Setup

### Backend Requirements
```bash
Python 3.11+
pip install fastapi==0.104.1 uvicorn==0.24.0 pydantic==2.5.0 python-multipart==0.0.6
pip install pytest==7.4.3 pytest-asyncio==0.21.1 httpx==0.25.2
```

### Frontend Requirements
```bash
Node.js 18+ and npm
npx create-react-app ecg-frontend
npm install recharts@2.10.0 axios@1.6.2 react-router-dom@6.20.0
npm install --save-dev @testing-library/react@14.1.2 @testing-library/jest-dom@6.1.5
```

### Running Locally
```bash
# Backend (from /backend)
uvicorn app.main:app --reload --port 8000

# Frontend (from /frontend)
npm start  # Runs on port 3000, proxies API to localhost:8000
```

## Open Questions Resolved

1. **Waveform precision for large datasets**: Use LTTB downsampling algorithm for display, keep original data
2. **Empty/invalid file handling**: Server-side validation with line-by-line error reporting
3. **Annotation timestamp precision**: Store as float (seconds with millisecond precision)
4. **Session management**: In-memory dictionary keyed by session ID from HTTPOnly cookie
5. **Example data format**: Bundled static/example.txt with comments, visualized on login page
6. **Login page implementation**: Simple form with admin/admin, show example data below
7. **Python preference**: Confirmed - using FastAPI (Python) per user request

## Next Steps (Phase 1)

1. ✅ Generate data-model.md defining entities
2. ✅ Create OpenAPI contract in contracts/openapi.yml
3. ✅ Write quickstart.md with setup instructions
4. ✅ Update agent context file
