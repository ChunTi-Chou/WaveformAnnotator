# ECG Waveform Annotator

A web-based application for annotating ECG (electrocardiogram) signals. Upload time-series data, visualize waveforms, add annotations, and export results for further analysis.

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-green.svg)
![React](https://img.shields.io/badge/react-19.1.1-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ⚠️ Important Notice

**This is a demonstration project for testing the [spec-kit](https://github.com/peterqliu/spec-kit) specification-driven development tool.**

- 🎯 **Purpose**: Educational and tool evaluation only
- 🚫 **Not for Clinical Use**: This application is NOT intended for medical diagnosis, treatment, or clinical decision-making
- 📚 **Demo Only**: Used to explore spec-kit's workflow for building applications from specifications
- ⚠️ **No Medical Validation**: Has not undergone clinical validation or regulatory approval

## 🎯 Features

- **📁 File Upload**: Upload `.txt` files containing ECG time-series data
- **📊 Waveform Visualization**: Interactive chart with Recharts library
- **⚙️ Adjustable Sampling Rate**: Configure sampling rate (1-10,000 Hz) to match your data
- **📍 Annotations**: Click to add markers, click again to remove (up to 10 annotations)
- **💾 CSV Export**: Download annotations as CSV for further analysis
- **🔒 Authentication**: Simple session-based login (admin/admin)
- **📝 Example Data**: Pre-loaded example to explore features

## 🚀 Quick Start

### Prerequisites

- **Python**: 3.11 or higher
- **uv**: Fast Python package installer ([installation guide](https://github.com/astral-sh/uv))
- **Node.js**: 18 or higher
- **npm**: 9 or higher

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd spec-kit-test
   git checkout 001-ecg-waveform-annotator
   ```

2. **Backend Setup**
   ```bash
   cd backend
   
   # Install dependencies with uv
   uv pip install -r requirements.txt
   
   # Run the server
   uv run uvicorn app.main:app --reload --port 8000
   ```
   
   ✅ Backend running at: http://localhost:8000
   
   📚 API docs available at: http://localhost:8000/docs
   

3. **Frontend Setup** (in a new terminal)
   ```bash
   cd frontend
   
   # Install dependencies
   npm install
   
   # Start development server
   npm run dev
   ```
   
   ✅ Frontend running at: http://localhost:5173

## 📖 Usage

### 1. Login
- Navigate to http://localhost:5173
- Login with:
  - **Username**: `admin`
  - **Password**: `admin`

### 2. Upload ECG Data

**Option A: Load Example Data**
- Click **"Load Example Data"** button
- View pre-loaded ECG waveform with 1000 data points

**Option B: Upload Your Own File**
- Click **"Choose .txt file"** and select your file
- Click **"Upload"** button
- File format: one numeric value per line
  ```
  # ECG Data - Comments start with #
  0.05
  0.12
  0.18
  0.25
  ...
  ```

### 3. Adjust Sampling Rate
- Enter sampling rate in Hz (1-10,000)
- Waveform time axis updates automatically
- Default: 250 Hz

### 4. Annotate Waveform (Coming Soon - Phase 4)
- Click on waveform to add annotation marker
- Click marker to remove it
- Maximum 10 annotations allowed

### 5. Export Annotations (Coming Soon - Phase 5)
- Click **"Export"** button
- Download `annotations.csv` with timestamps

## 🏗️ Project Structure

```
spec-kit-test/
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── main.py            # Application entry point
│   │   ├── api/               # API endpoints
│   │   │   ├── auth.py        # Authentication routes
│   │   │   └── ecg.py         # ECG data routes
│   │   ├── core/              # Core functionality
│   │   │   ├── config.py      # Configuration
│   │   │   ├── security.py    # Authentication logic
│   │   │   └── session.py     # Session management
│   │   ├── models/            # Data models
│   │   │   ├── user.py
│   │   │   ├── session.py
│   │   │   └── ecg_signal.py
│   │   ├── services/          # Business logic
│   │   │   ├── ecg_parser.py  # File parsing
│   │   │   └── validator.py   # Data validation
│   │   └── static/
│   │       └── example.txt    # Example ECG data
│   ├── tests/                 # Backend tests
│   │   ├── contract/          # API contract tests
│   │   ├── integration/       # Integration tests
│   │   └── unit/              # Unit tests
│   └── requirements.txt
│
├── frontend/                   # React frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── FileUploader.jsx
│   │   │   └── WaveformViewer.jsx
│   │   ├── pages/             # Page components
│   │   │   ├── LoginPage.jsx
│   │   │   └── AnnotatorPage.jsx
│   │   ├── services/          # API clients
│   │   │   └── auth.js
│   │   └── App.jsx            # Main app component
│   └── package.json
│
└── specs/                      # Feature specifications
    └── 001-ecg-waveform-annotator/
        ├── spec.md            # Feature specification
        ├── plan.md            # Implementation plan
        ├── data-model.md      # Data models
        ├── tasks.md           # Task tracking
        └── contracts/
            └── openapi.yml    # API specification
```

## 🧪 Testing

### Backend Tests
```bash
cd backend

# Run all tests
uv run pytest

# Run specific test suites
uv run pytest tests/contract/      # Contract tests
uv run pytest tests/integration/   # Integration tests
uv run pytest tests/unit/          # Unit tests

# With coverage
uv run pytest --cov=app --cov-report=html
```

**Current Test Status**: ✅ 6/6 contract tests passing

### Frontend Tests
```bash
cd frontend

# Run all tests
npm test

# With coverage
npm test -- --coverage
```

## 📡 API Endpoints

### Authentication
- `POST /api/auth/login` - Login with username/password
- `POST /api/auth/logout` - End session
- `GET /api/auth/status` - Check authentication status

### ECG Data
- `POST /api/ecg/upload` - Upload ECG data file
- `GET /api/ecg/current` - Get current session's ECG data
- `GET /api/ecg/example` - Load example ECG data

### Annotations (Coming Soon)
- `GET /api/annotations` - List all annotations
- `POST /api/annotations` - Create annotation
- `DELETE /api/annotations/{id}` - Delete annotation
- `GET /api/annotations/export` - Export as CSV

📚 **Full API Documentation**: http://localhost:8000/docs (when backend is running)

## 🛠️ Development

### Running Tests During Development
```bash
# Backend (auto-reload on file changes)
uv run uvicorn app.main:app --reload

# Frontend (hot module replacement)
npm run dev

# Run tests in watch mode
uv run pytest --watch  # Backend
npm test               # Frontend
```

### Code Quality
```bash
# Backend linting
cd backend
uv run ruff check .

# Frontend linting
cd frontend
npm run lint
```

## 📋 Implementation Status

### ✅ Phase 1: Project Setup (Complete)
- [x] Backend structure
- [x] Frontend structure  
- [x] Dependencies installed
- [x] Servers running

### ✅ Phase 2: Authentication & Core API (Complete)
- [x] User authentication
- [x] Session management
- [x] Protected routes
- [x] Login/logout flow

### ✅ Phase 3: Upload & View Waveform (Complete)
- [x] File upload functionality
- [x] ECG data parsing
- [x] Waveform visualization
- [x] Sampling rate control
- [x] Example data endpoint
- [x] All contract tests passing

### 🚧 Phase 4: Annotation (In Progress)
- [ ] Annotation data model
- [ ] Create/delete annotation endpoints
- [ ] Click-to-annotate UI
- [ ] Visual markers on waveform
- [ ] 10-annotation limit

### 📅 Phase 5: Export (Planned)
- [ ] CSV export service
- [ ] Export endpoint
- [ ] Download button

### 📅 Phase 6: Testing & Polish (Planned)
- [ ] Integration tests
- [ ] Frontend tests
- [ ] UI refinements
- [ ] Documentation updates

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Kill process on port 8000 (macOS/Linux)
lsof -ti:8000 | xargs kill -9

# Kill process on port 5173 (macOS/Linux)
lsof -ti:5173 | xargs kill -9
```

### CORS Errors
- Ensure backend is running on port 8000
- Verify CORS middleware in `backend/app/main.py`
- Check frontend API URLs in service files

### File Upload Issues
Common causes:
- File is not `.txt` format
- File contains non-numeric values (except comment lines starting with `#`)
- File is larger than 10MB
- Not logged in (authentication required)

### Session Expired
Sessions expire after 30 minutes of inactivity. Solution:
1. Logout
2. Login again
3. Re-upload your data

## 📚 Documentation

- **[Feature Specification](specs/001-ecg-waveform-annotator/spec.md)**: Complete feature requirements
- **[Implementation Plan](specs/001-ecg-waveform-annotator/plan.md)**: Technical decisions and architecture
- **[Data Model](specs/001-ecg-waveform-annotator/data-model.md)**: Entity definitions and validation rules
- **[Quickstart Guide](specs/001-ecg-waveform-annotator/quickstart.md)**: Detailed setup instructions
- **[OpenAPI Specification](specs/001-ecg-waveform-annotator/contracts/openapi.yml)**: Complete API contract

## 🤝 Contributing

This project follows a specification-driven development approach:

1. Review the [specification](specs/001-ecg-waveform-annotator/spec.md)
2. Check [tasks.md](specs/001-ecg-waveform-annotator/tasks.md) for current progress
3. Create feature branch from `001-ecg-waveform-annotator`
4. Implement with tests
5. Submit pull request

## ⚖️ Disclaimer

**THIS SOFTWARE IS PROVIDED FOR EDUCATIONAL AND DEMONSTRATION PURPOSES ONLY.**

This application is a proof-of-concept project created to evaluate the spec-kit tool's specification-driven development workflow. It is **NOT** a medical device and has **NOT** been validated for clinical use.

**Do not use this software for:**
- Medical diagnosis
- Patient treatment decisions
- Clinical research
- Any healthcare-related activities

If you need ECG analysis tools for medical purposes, please consult qualified healthcare professionals and use FDA-approved or CE-marked medical devices.

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- **[spec-kit](https://github.com/peterqliu/spec-kit)**: Specification-driven development tool that guided this project
- **FastAPI**: Modern, fast web framework for Python
- **React**: Component-based UI library
- **Recharts**: React charting library
- **Vite**: Next-generation frontend tooling

## 📞 Support

For issues or questions:
1. Check the [Quickstart Guide](specs/001-ecg-waveform-annotator/quickstart.md)
2. Review API documentation at http://localhost:8000/docs
3. Check backend logs in terminal running uvicorn
4. Check frontend console in browser DevTools

---

**Current Version**: 1.0.0 (Phase 3 Complete)  
**Last Updated**: 2025-10-30  
**Branch**: `001-ecg-waveform-annotator`
