import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const ResultsDashboard = ({ results }) => {
    if (!results) return null;

    return (
        <div className="p-6 bg-white rounded-lg shadow-md mt-6">
            <h2 className="text-xl font-bold mb-4">Anonymization Results</h2>

            <div className="mb-6">
                <h3 className="text-lg font-semibold">Recommended Configuration</h3>
                <p>Level: {results.best_config.level}</p>
                <p>Utility: {results.best_config.utility.toFixed(2)}</p>
                <p>Privacy Score: {results.best_config.privacy_score}</p>

                <a
                    href="http://localhost:8000/api/v1/dataset/download"
                    className="inline-block mt-4 bg-blue-600 text-white py-2 px-4 rounded hover:bg-blue-700 font-medium"
                    target="_blank"
                    rel="noopener noreferrer"
                >
                    Download Result (ZIP)
                </a>
            </div>

            <div className="h-64">
                <h3 className="text-lg font-semibold mb-2">Trade-off Analysis</h3>
                <ResponsiveContainer width="100%" height="100%">
                    <BarChart
                        data={results.all_results}
                        margin={{ top: 5, right: 30, left: 20, bottom: 5 }}
                    >
                        <CartesianGrid strokeDasharray="3 3" />
                        <XAxis dataKey="level" label={{ value: 'Generalization Level', position: 'insideBottom', offset: -5 }} />
                        <YAxis />
                        <Tooltip />
                        <Legend />
                        <Bar dataKey="utility" fill="#8884d8" name="Utility" />
                        <Bar dataKey="privacy_score" fill="#82ca9d" name="Privacy Score" />
                    </BarChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
};

export default ResultsDashboard;
