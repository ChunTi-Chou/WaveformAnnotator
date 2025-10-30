from pydantic import BaseModel
from typing import List

from pydantic import BaseModel, Field
from typing import List

class Annotation(BaseModel):
    """Represents a single annotation on the ECG signal."""
    sample_index: int = Field(..., description="The index of the data point in the signal's data array.")
    description: str = Field("", description="An optional description for the annotation.")

class ECGSignal(BaseModel):
    """Represents the full ECG signal data, including all data points and annotations."""
    filename: str
    sampling_rate: int
    data: List[float]
    annotations: List[Annotation] = Field(default_factory=list, description="A list of annotations made on the signal.")

class ECGSignalPublic(BaseModel):
    """A public-facing model of the ECG signal, omitting the full data array for brevity."""
    filename: str
    sampling_rate: int
    data_points: int


