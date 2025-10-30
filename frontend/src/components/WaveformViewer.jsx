import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import './WaveformViewer.css';

/**
 * WaveformViewer Component
 * 
 * Displays ECG waveform data as an interactive chart.
 * 
 * Props:
 * - data: Array of ECG signal values
 * - samplingRate: Sampling rate in Hz (default: 250)
 * - filename: Name of the file being displayed
 */
function WaveformViewer({ data, samplingRate = 250, filename }) {
  if (!data || data.length === 0) {
    return (
      <div className="waveform-viewer empty">
        <div className="empty-state">
          <h3>No ECG Data Loaded</h3>
          <p>Upload a file or load example data to view the waveform.</p>
        </div>
      </div>
    );
  }

  // Transform data for Recharts
  // Calculate time in seconds for each data point
  const chartData = data.map((value, index) => ({
    index,
    time: (index / samplingRate).toFixed(3), // Time in seconds
    amplitude: value,
  }));

  // Calculate statistics
  const maxAmplitude = Math.max(...data);
  const minAmplitude = Math.min(...data);
  const duration = (data.length / samplingRate).toFixed(2);

  return (
    <div className="waveform-viewer">
      <div className="waveform-header">
        <h2>ECG Waveform Viewer</h2>
        {filename && <span className="filename">{filename}</span>}
      </div>

      <div className="waveform-stats">
        <div className="stat">
          <span className="stat-label">Sampling Rate:</span>
          <span className="stat-value">{samplingRate} Hz</span>
        </div>
        <div className="stat">
          <span className="stat-label">Duration:</span>
          <span className="stat-value">{duration} seconds</span>
        </div>
        <div className="stat">
          <span className="stat-label">Data Points:</span>
          <span className="stat-value">{data.length}</span>
        </div>
        <div className="stat">
          <span className="stat-label">Amplitude Range:</span>
          <span className="stat-value">{minAmplitude.toFixed(2)} to {maxAmplitude.toFixed(2)}</span>
        </div>
      </div>

      <div className="chart-container">
        <ResponsiveContainer width="100%" height={400}>
          <LineChart
            data={chartData}
            margin={{ top: 5, right: 30, left: 20, bottom: 5 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#e0e0e0" />
            <XAxis
              dataKey="time"
              label={{ value: 'Time (s)', position: 'insideBottom', offset: -5 }}
              stroke="#666"
            />
            <YAxis
              label={{ value: 'Amplitude (mV)', angle: -90, position: 'insideLeft' }}
              stroke="#666"
            />
            <Tooltip
              content={({ active, payload }) => {
                if (active && payload && payload.length) {
                  return (
                    <div className="custom-tooltip">
                      <p><strong>Time:</strong> {payload[0].payload.time} s</p>
                      <p><strong>Amplitude:</strong> {payload[0].value.toFixed(3)} mV</p>
                      <p><strong>Index:</strong> {payload[0].payload.index}</p>
                    </div>
                  );
                }
                return null;
              }}
            />
            <Line
              type="monotone"
              dataKey="amplitude"
              stroke="#007bff"
              strokeWidth={1.5}
              dot={false}
              isAnimationActive={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div className="chart-instructions">
        <p><strong>Tip:</strong> Hover over the chart to see detailed values at each point.</p>
      </div>
    </div>
  );
}

export default WaveformViewer;
