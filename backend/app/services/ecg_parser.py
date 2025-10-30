from typing import List
import io

class ECGParsingError(Exception):
    """Custom exception for errors during ECG data parsing."""
    pass

def parse_ecg_data(file_contents: bytes) -> List[float]:
    """
    Parses the content of a .txt file into a list of floats.

    The file is expected to contain one numerical value per line.
    Empty lines or lines that cannot be converted to float will be ignored.

    Args:
        file_contents: The raw byte content of the uploaded file.

    Returns:
        A list of floats representing the ECG signal data.
        
    Raises:
        ECGParsingError: If the file is invalid or contains no valid data.
    """
    data: List[float] = []
    try:
        # Use io.StringIO for efficient line-by-line reading from the decoded string
        text_stream = io.StringIO(file_contents.decode('utf-8'))
        for line_num, line in enumerate(text_stream, start=1):
            cleaned_line = line.strip()
            # Skip empty lines and comment lines (starting with #)
            if not cleaned_line or cleaned_line.startswith('#'):
                continue
            try:
                data.append(float(cleaned_line))
            except ValueError as ve:
                # Raise an error instead of ignoring non-numeric lines
                raise ECGParsingError(
                    f"Invalid data at line {line_num}: '{cleaned_line}' cannot be converted to a number."
                ) from ve
        
        if not data:
            raise ECGParsingError("No valid numerical data points found in the file.")
            
        return data
    except UnicodeDecodeError as e:
        raise ECGParsingError("File encoding is not valid UTF-8.") from e
    except Exception as e:
        # Catch any other unexpected errors during parsing
        raise ECGParsingError(f"An unexpected error occurred during parsing: {e}") from e

