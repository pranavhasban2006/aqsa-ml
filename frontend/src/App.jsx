import React, { useState } from 'react';
import DatasetUpload from './components/DatasetUpload';
import PrivacyControls from './components/PrivacyControls';
import ResultsDashboard from './components/ResultsDashboard';

function App() {
  const [datasetInfo, setDatasetInfo] = useState(null);
  const [privacyConfig, setPrivacyConfig] = useState({ k: 5, l: 2, t: 20 });
  const [optimizationResults, setOptimizationResults] = useState(null);

  const handleOptimization = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/dataset/optimize', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(privacyConfig),
      });

      if (!response.ok) {
        throw new Error('Optimization failed');
      }

      const data = await response.json();
      setOptimizationResults(data);
    } catch (error) {
      console.error("Error optimizing:", error);
      alert("Optimization failed. Ensure the backend is running.");
    }
  };

  return (
    <div className="min-h-screen bg-slate-100 p-8">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-slate-900">AQSA-ML</h1>
        <p className="text-slate-600">Adaptive Query-Aware Semantic Anonymization</p>
      </header>

      <div className="max-w-6xl mx-auto">
        <DatasetUpload onUploadSuccess={setDatasetInfo} />

        {datasetInfo && (
          <>
            <div className="mt-4 p-4 bg-blue-50 border border-blue-200 rounded text-blue-800">
              Loaded dataset: {datasetInfo.rows} rows, {datasetInfo.columns.length} columns.
            </div>

            <PrivacyControls
              config={privacyConfig}
              setConfig={setPrivacyConfig}
              onOptimize={handleOptimization}
            />
          </>
        )}

        {optimizationResults && (
          <ResultsDashboard results={optimizationResults} />
        )}
      </div>
    </div>
  );
}

export default App;
