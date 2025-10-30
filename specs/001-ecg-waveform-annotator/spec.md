# Feature Specification: ECG Waveform Annotator

**Feature Branch**: `001-ecg-waveform-annotator`  
**Created**: 2025-10-28  
**Status**: Draft  
**Input**: User description: "Building a web-base application for annotating ECG signals. Users shall be able to upload a .txt file. the .txt file contains a series of numbers (a time series). So the webpage need to show the waveform, according to the sampleing rate, so a sampling rate config can be modified as a component on the webpage. I can click the waveform so a specific time will be marked. Users can do 10 marks at most. click again can remove the mark. after annotating, users can export the annotation file."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Upload and View ECG Waveform (Priority: P1)

As a medical researcher, I want to upload a text file containing ECG data and see it rendered as a waveform so that I can visually inspect the signal. I also need to be able to adjust the sampling rate to ensure the time scale is accurate.

**Why this priority**: This is the core functionality; without it, no annotation can occur.

**Independent Test**: Can be fully tested by uploading a valid `.txt` file and verifying that a waveform is displayed. The user should be able to change the sampling rate and see the waveform's x-axis scale update accordingly.

**Acceptance Scenarios**:

1.  **Given** I am on the application's main page, **When** I select a valid `.txt` file containing a series of numbers, **Then** the application should display a waveform graph of the data.
2.  **Given** a waveform is displayed, **When** I change the value in the "Sampling Rate" input, **Then** the waveform's time axis should rescale to reflect the new rate.
3.  **Given** I select an invalid file type (e.g., a `.jpg`), **When** I try to upload it, **Then** the system should show an error message indicating that only `.txt` files are allowed.

---

### User Story 2 - Annotate Waveform (Priority: P2)

As a medical researcher, I want to click on specific points on the waveform to create time-based markers (annotations) so that I can identify significant events in the ECG signal. I should be able to add and remove these markers easily.

**Why this priority**: This is the primary purpose of the application—enabling annotation.

**Independent Test**: Can be tested by clicking on a displayed waveform, verifying that a marker appears, and then clicking the marker again to ensure it is removed.

**Acceptance Scenarios**:

1.  **Given** a waveform is displayed, **When** I click on a point on the waveform, **Then** a visual marker should appear at that specific time point.
2.  **Given** a marker exists on the waveform, **When** I click on that marker again, **Then** the marker should be removed.
3.  **Given** I have already placed 10 markers, **When** I try to click a new point on the waveform, **Then** no new marker should be created, and the system should display a message indicating the maximum number of annotations has been reached.

---

### User Story 3 - Export Annotations (Priority: P3)

As a medical researcher, I want to export the annotations I have created so that I can use them for further analysis in other tools.

**Why this priority**: This allows the user to get their work out of the system, making the tool useful in a broader workflow.

**Independent Test**: Can be tested by creating at least one annotation and clicking the "Export" button, then verifying a file is downloaded.

**Acceptance Scenarios**:

1.  **Given** I have added at least one annotation to the waveform, **When** I click the "Export" button, **Then** the browser should download a CSV file named `annotations.csv` containing the timestamps of the annotations.

---

### Edge Cases

-   What happens when the uploaded `.txt` file is empty or contains non-numeric data?
-   How does the system handle very large time-series data? Does it need to downsample or virtualize the rendering?
-   What is the precision of the timestamp for each annotation?

## Requirements *(mandatory)*

### Functional Requirements

-   **FR-001**: System MUST allow users to upload a `.txt` file.
-   **FR-002**: System MUST parse the `.txt` file, assuming one numerical data point per line.
-   **FR-003**: System MUST render the parsed data as a 2D line graph (waveform).
-   **FR-004**: Users MUST be able to input and modify a sampling rate value.
-   **FR-005**: System MUST allow users to add an annotation by clicking on the waveform.
-   **FR-006**: System MUST allow users to remove an existing annotation by clicking on it.
-   **FR-007**: System MUST limit the total number of concurrent annotations to 10.
-   **FR-008**: System MUST provide a mechanism to export the created annotations as a CSV file. The file will contain a single column named "timestamp".
-   **FR-009**: System MUST display an error if the user tries to upload a file that is not a `.txt` file.
-   **FR-010**: System MUST display a notification when the user tries to exceed the maximum number of annotations.

### Key Entities *(include if feature involves data)*

-   **ECG Signal**: Represents the time-series data from the uploaded file. Attributes: data points (array of numbers).
-   **Annotation**: Represents a user-defined marker on the signal. Attributes: timestamp.
-   **Configuration**: Represents user-configurable settings. Attributes: sampling rate.

## Success Criteria *(mandatory)*

### Measurable Outcomes

-   **SC-001**: A user can successfully upload a file, view the waveform, and place an annotation in under 60 seconds.
-   **SC-002**: 95% of users can successfully export their annotations without errors.
-   **SC-003**: The application can render a file with 10,000 data points in under 2 seconds.
-   **SC-004**: The visual feedback for adding and removing an annotation must occur in less than 200ms.

## Assumptions

-   The input `.txt` file contains a single column of numbers, with each number on a new line.
-   The numbers in the file represent the amplitude of the ECG signal at sequential time steps.
-   The user is responsible for knowing the correct sampling rate of their data.
