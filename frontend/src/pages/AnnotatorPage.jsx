import { useState, useEffect } from 'react';
import FileUploader from '../components/FileUploader';
import WaveformViewer from '../components/WaveformViewer';
import './AnnotatorPage.css';

/**
 * AnnotatorPage Component
 * 
 * Main page for the ECG Waveform Annotator application.
 * Orchestrates file upload, waveform display, and sampling rate control.
 */
function AnnotatorPage({ user, onLogout }) {
  const [ecgData, setEcgData] = useState(null);
  const [samplingRate, setSamplingRate] = useState(250);
  const [isLoading, setIsLoading] = useState(true);

  // On component mount, try to fetch the current ECG signal
  useEffect(() => {
    fetchCurrentSignal();
  }, []);

  const fetchCurrentSignal = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/ecg/current', {
        credentials: 'include',
      });

      if (response.ok) {
        const data = await response.json();
        setEcgData(data);
        setSamplingRate(data.sampling_rate || 250);
      }
    } catch (error) {
      console.log('No current signal loaded');
    } finally {
      setIsLoading(false);
    }
  };

  const handleUploadSuccess = (data) => {
    // Fetch the full signal data
    fetchCurrentSignal();
  };

  const handleLoadExample = (data) => {
    setEcgData(data);
    setSamplingRate(data.sampling_rate || 250);
  };

  const handleSamplingRateChange = (event) => {
    const newRate = parseInt(event.target.value, 10);
    if (newRate > 0) {
      setSamplingRate(newRate);
    }
  };

  if (isLoading) {
    return (
      <div className="annotator-page">
        <div className="loading">Loading...</div>
      </div>
    );
  }

  return (
    <div className="annotator-page">
      <header className="page-header">
        <div className="header-content">
          <div>
            <h1>ECG Waveform Annotator</h1>
            <p>Upload and visualize ECG signal data</p>
          </div>
          <div className="user-info">
            <span>Welcome, {user.username}!</span>
            <button onClick={onLogout} className="btn-logout">Logout</button>
          </div>
        </div>
      </header>

      <main className="page-content">
        <FileUploader
          onUploadSuccess={handleUploadSuccess}
          onLoadExample={handleLoadExample}
        />

        <div className="controls-section">
          <div className="sampling-rate-control">
            <label htmlFor="sampling-rate">
              <strong>Sampling Rate (Hz):</strong>
            </label>
            <input
              id="sampling-rate"
              type="number"
              value={samplingRate}
              onChange={handleSamplingRateChange}
              min="1"
              max="10000"
              step="1"
            />
            <span className="control-hint">
              Adjust the sampling rate to correctly interpret the time axis
            </span>
          </div>
        </div>

        <WaveformViewer
          data={ecgData?.data}
          samplingRate={samplingRate}
          filename={ecgData?.filename}
        />
      </main>
    </div>
  );
}

export default AnnotatorPage;
