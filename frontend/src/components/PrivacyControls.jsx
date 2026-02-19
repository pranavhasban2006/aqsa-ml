import React from 'react';

const PrivacyControls = ({ config, setConfig, onOptimize }) => {
    const handleChange = (e) => {
        const { name, value } = e.target;
        setConfig(prev => ({ ...prev, [name]: parseInt(value) }));
    };

    return (
        <div className="p-6 bg-white rounded-lg shadow-md mt-6">
            <h2 className="text-xl font-bold mb-4">Privacy Constraints</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div>
                    <label className="block text-sm font-medium text-slate-700">k-Anonymity ({config.k})</label>
                    <input
                        type="range"
                        name="k"
                        min="2"
                        max="100"
                        value={config.k}
                        onChange={handleChange}
                        className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer"
                    />
                </div>
                <div>
                    <label className="block text-sm font-medium text-slate-700">l-Diversity ({config.l})</label>
                    <input
                        type="range"
                        name="l"
                        min="2"
                        max="10"
                        value={config.l}
                        onChange={handleChange}
                        className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer"
                    />
                </div>
                <div>
                    <label className="block text-sm font-medium text-slate-700">t-Closeness ({config.t / 100})</label>
                    <input
                        type="range"
                        name="t"
                        min="1"
                        max="100"
                        value={config.t}
                        onChange={handleChange}
                        className="w-full h-2 bg-slate-200 rounded-lg appearance-none cursor-pointer"
                    />
                </div>
            </div>
            <button
                onClick={onOptimize}
                className="mt-6 w-full bg-green-600 text-white py-2 px-4 rounded hover:bg-green-700"
            >
                Run Optimization
            </button>
        </div>
    );
};

export default PrivacyControls;
