# Data Model: ECG Waveform Annotator

**Feature**: ECG Waveform Annotator  
**Date**: 2025-10-28  
**Phase**: 1 - Data Model Design

## Overview

This document defines the core data entities for the ECG Waveform Annotator application. All entities are stored in-memory during user sessions and cleared on logout.

---

## Entities

### 1. User

Represents an authenticated user of the system.

**Attributes**:

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `username` | string | User identifier | Must be "admin" for MVP |
| `session_id` | string (UUID) | Unique session identifier | Auto-generated on login |
| `created_at` | datetime | Session creation timestamp | Auto-generated |
| `last_access` | datetime | Last activity timestamp | Updated on each request |
| `is_authenticated` | boolean | Authentication status | True after successful login |

**Lifecycle**:
- Created on successful login (POST /api/auth/login)
- Updated on each authenticated request (last_access)
- Deleted on logout (POST /api/auth/logout)
- Auto-expires after 30 minutes of inactivity

**Relationships**:
- One User has one ECGSignal (session-scoped)
- One User has many Annotations (session-scoped)

---

### 2. ECGSignal

Represents time-series ECG data uploaded by the user.

**Attributes**:

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `data` | list[float] | Array of amplitude values (mV) | Non-empty, all numeric |
| `sampling_rate` | integer | Samples per second (Hz) | Range: 1-10000, default: 250 |
| `duration` | float | Signal duration in seconds | Calculated: len(data) / sampling_rate |
| `uploaded_at` | datetime | Upload timestamp | Auto-generated |
| `filename` | string | Original filename | Max 255 chars, .txt extension |
| `is_example` | boolean | Whether this is example data | True if loaded via /api/ecg/example |

**Validation Rules**:
- `data`: Must contain at least 10 data points, max 1,000,000 (10MB file ~= 1M points)
- `sampling_rate`: Must be positive integer between 1 and 10,000 Hz
- `filename`: Must end with .txt extension
- All values in `data` must be valid floats (allow negative values for ECG signals)

**Derived Fields**:
```python
duration = len(data) / sampling_rate
timestamps = [i / sampling_rate for i in range(len(data))]
```

**Lifecycle**:
- Created on file upload (POST /api/ecg/upload) or example load (GET /api/ecg/example)
- Updated when sampling_rate changes (PUT /api/ecg/sampling-rate)
- Deleted on logout or new upload (replaces previous)

**Relationships**:
- Belongs to one User (session-scoped)
- Has many Annotations

---

### 3. Annotation

Represents a user-marked point on the ECG waveform.

**Attributes**:

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `id` | integer | Unique annotation identifier | Auto-increment starting at 1 |
| `timestamp` | float | Time position in seconds | Must be within signal duration |
| `data_index` | integer | Index in ECG data array | Calculated from timestamp |
| `amplitude` | float | ECG amplitude at this point | Read from data[data_index] |
| `created_at` | datetime | Creation timestamp | Auto-generated |

**Validation Rules**:
- `timestamp`: Must be >= 0 and <= ECGSignal.duration
- `data_index`: Calculated as round(timestamp * sampling_rate), must be valid array index
- Maximum 10 annotations per session (business rule per spec)

**Derived Fields**:
```python
data_index = round(timestamp * sampling_rate)
amplitude = ecg_signal.data[data_index]
```

**Lifecycle**:
- Created on waveform click (POST /api/annotations)
- Deleted on marker click (DELETE /api/annotations/{id})
- All deleted on logout or new ECG upload

**Relationships**:
- Belongs to one User (session-scoped)
- References one ECGSignal (via timestamp/data_index)

---

### 4. Session

Represents the in-memory storage container for user data.

**Attributes**:

| Field | Type | Description | Validation |
|-------|------|-------------|------------|
| `session_id` | string (UUID) | Unique session identifier | Generated on login |
| `user` | User | Authenticated user object | Must exist |
| `ecg_signal` | ECGSignal \| null | Current ECG data | Optional until upload |
| `annotations` | list[Annotation] | List of annotations | Max 10 items |
| `created_at` | datetime | Session creation time | Auto-generated |
| `last_access` | datetime | Last activity time | Updated on request |

**Validation Rules**:
- `session_id`: Must be valid UUIDv4
- `annotations`: Max length 10 (enforced by POST /api/annotations)
- Session expires if `last_access` > 30 minutes ago

**Storage Structure** (Python):
```python
sessions: dict[str, Session] = {
    "uuid-1234-5678": {
        "user": User(...),
        "ecg_signal": ECGSignal(...),
        "annotations": [Annotation(...), ...],
        "created_at": datetime(...),
        "last_access": datetime(...)
    }
}
```

**Lifecycle**:
- Created on login
- Updated on each request (last_access, ecg_signal, annotations)
- Cleaned up on logout or expiration

---

## State Transitions

### User Authentication Flow

```
[Unauthenticated] --login(admin/admin)--> [Authenticated] --logout()--> [Unauthenticated]
                                                 |
                                          auto-expire(30min)
                                                 |
                                                 v
                                         [Unauthenticated]
```

### ECG Data Flow

```
[No Data] --upload(file)--> [Data Loaded] --upload(new)--> [Data Replaced]
            |                       |
            |                       v
            |               change_sampling_rate()
            |                       |
            v                       v
        load_example()          [Data Updated]
```

### Annotation Flow

```
[0 Annotations] --add()--> [N Annotations] --add()--> [10 Annotations]
                                  |                          |
                                  |                     add() rejected
                                  |                          
                              remove(id)                     
                                  |                          
                                  v                          
                            [N-1 Annotations]
```

---

## Data Validation Summary

### File Upload Validation

**Client-Side**:
1. Check file extension is .txt
2. Check file size <= 10MB
3. Provide immediate feedback

**Server-Side**:
1. Verify MIME type is text/plain
2. Parse line-by-line:
   - Skip lines starting with # (comments)
   - Validate each line is a valid float
   - Collect errors for user-friendly reporting
3. Verify total points >= 10 and <= 1,000,000
4. Return detailed error if validation fails

**Error Response Example**:
```json
{
  "error": {
    "code": "INVALID_FILE_CONTENT",
    "message": "File contains invalid numeric values",
    "details": {
      "invalid_lines": [
        {"line": 42, "value": "not_a_number"},
        {"line": 58, "value": ""}
      ],
      "total_errors": 2
    }
  }
}
```

### Sampling Rate Validation

**Client-Side**:
- Input type="number" with min=1, max=10000
- Immediate validation on change

**Server-Side**:
- Pydantic validator: range check 1-10000
- Default value: 250 Hz if not provided

### Annotation Validation

**Client-Side**:
- Disable add action when count >= 10
- Show warning message

**Server-Side**:
- Verify timestamp within [0, duration]
- Verify annotation count < 10
- Calculate valid data_index

---

## CSV Export Format

When users export annotations (GET /api/annotations/export), the response is a CSV file with this structure:

**Filename**: `annotations.csv`

**Content**:
```csv
timestamp
0.125
0.456
1.234
2.789
```

**Format Specification**:
- Header row: "timestamp"
- One row per annotation
- Timestamps in seconds (float, 3 decimal places)
- Sorted in ascending order
- UTF-8 encoding
- CRLF line endings (\r\n)

---

## Implementation Notes

### Pydantic Models (Backend)

```python
from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import List, Optional

class User(BaseModel):
    username: str
    session_id: str
    created_at: datetime
    last_access: datetime
    is_authenticated: bool = True

class ECGSignal(BaseModel):
    data: List[float] = Field(min_items=10, max_items=1_000_000)
    sampling_rate: int = Field(ge=1, le=10_000, default=250)
    duration: float
    uploaded_at: datetime
    filename: str = Field(max_length=255)
    is_example: bool = False
    
    @validator('filename')
    def validate_filename(cls, v):
        if not v.endswith('.txt'):
            raise ValueError('Filename must end with .txt')
        return v

class Annotation(BaseModel):
    id: int
    timestamp: float = Field(ge=0.0)
    data_index: int
    amplitude: float
    created_at: datetime

class Session(BaseModel):
    session_id: str
    user: User
    ecg_signal: Optional[ECGSignal] = None
    annotations: List[Annotation] = Field(default_factory=list, max_items=10)
    created_at: datetime
    last_access: datetime
```

### React State (Frontend)

```typescript
interface User {
  username: string;
  isAuthenticated: boolean;
}

interface ECGSignal {
  data: number[];
  samplingRate: number;
  duration: number;
  filename: string;
  isExample: boolean;
}

interface Annotation {
  id: number;
  timestamp: number;
  amplitude: number;
}

interface AppState {
  user: User | null;
  ecgSignal: ECGSignal | null;
  annotations: Annotation[];
  isLoading: boolean;
  error: string | null;
}
```
