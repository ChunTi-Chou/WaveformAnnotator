import { useState } from 'react';
import './FileUploader.css';

/**
 * FileUploader Component
 * 
 * Allows users to upload a .txt file containing ECG data or load example data.
 * 
 * Props:
 * - onUploadSuccess: Callback function called when upload is successful
 * - onLoadExample: Callback function called when example data is requested
 */
function FileUploader({ onUploadSuccess, onLoadExample }) {
  const [file, setFile] = useState(null);
  const [isUploading, setIsUploading] = useState(false);
  const [error, setError] = useState(null);

  const handleFileChange = (event) => {
    const selectedFile = event.target.files[0];
    
    if (selectedFile) {
      // Validate file type
      if (!selectedFile.name.endsWith('.txt')) {
        setError('Please select a .txt file');
        setFile(null);
        return;
      }
      
      setFile(selectedFile);
      setError(null);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setError('Please select a file first');
      return;
    }

    setIsUploading(true);
    setError(null);

    const formData = new FormData();
    formData.append('file', file);

    try {
      const response = await fetch('http://localhost:8000/api/ecg/upload', {
        method: 'POST',
        body: formData,
        credentials: 'include', // Important: Include cookies for session
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Upload failed');
      }

      const data = await response.json();
      
      // Clear file input after successful upload
      setFile(null);
      
      // Call success callback
      if (onUploadSuccess) {
        onUploadSuccess(data);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setIsUploading(false);
    }
  };

  const handleLoadExample = async () => {
    setIsUploading(true);
    setError(null);

    try {
      const response = await fetch('http://localhost:8000/api/ecg/example', {
        method: 'GET',
        credentials: 'include',
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to load example');
      }

      const data = await response.json();
      
      // Call example loaded callback
      if (onLoadExample) {
        onLoadExample(data);
      }
    } catch (err) {
      setError(err.message);
    } finally {
      setIsUploading(false);
    }
  };

  return (
    <div className="file-uploader">
      <h2>Upload ECG Data</h2>
      
      <div className="upload-controls">
        <div className="file-input-group">
          <input
            type="file"
            accept=".txt"
            onChange={handleFileChange}
            disabled={isUploading}
            id="file-input"
          />
          <label htmlFor="file-input" className="file-input-label">
            {file ? file.name : 'Choose .txt file'}
          </label>
        </div>

        <button
          onClick={handleUpload}
          disabled={!file || isUploading}
          className="btn btn-primary"
        >
          {isUploading ? 'Uploading...' : 'Upload'}
        </button>

        <button
          onClick={handleLoadExample}
          disabled={isUploading}
          className="btn btn-secondary"
        >
          Load Example Data
        </button>
      </div>

      {error && (
        <div className="error-message">
          <strong>Error:</strong> {error}
        </div>
      )}

      <div className="upload-info">
        <p>Upload a .txt file containing one numerical value per line.</p>
        <p>Lines starting with # will be treated as comments and ignored.</p>
      </div>
    </div>
  );
}

export default FileUploader;
