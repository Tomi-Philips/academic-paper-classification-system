import React, { useState, useEffect } from 'react';
import { apiService } from '../../services/api';

const ApiTest = () => {
  const [status, setStatus] = useState('testing');
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    const testApi = async () => {
      try {
        setStatus('testing');
        const response = await apiService.testConnection();
        
        if (response.success) {
          setStatus('connected');
          setResult(response.data);
        } else {
          setStatus('failed');
          setError(response.error);
        }
      } catch (err) {
        setStatus('failed');
        setError(err.message);
      }
    };

    testApi();
  }, []);

  const getStatusColor = () => {
    switch (status) {
      case 'testing': return 'text-yellow-600';
      case 'connected': return 'text-green-600';
      case 'failed': return 'text-red-600';
      default: return 'text-gray-600';
    }
  };

  const getStatusText = () => {
    switch (status) {
      case 'testing': return 'Testing API connection...';
      case 'connected': return 'API Connected Successfully';
      case 'failed': return 'API Connection Failed';
      default: return 'Unknown status';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-4 mb-6">
      <h3 className="text-lg font-medium text-gray-900 mb-2">API Status</h3>
      <div className={`font-medium ${getStatusColor()}`}>
        {getStatusText()}
      </div>
      
      {result && (
        <div className="mt-2 text-sm text-gray-600">
          <p>Message: {result.message}</p>
          <p>Status: {result.status}</p>
        </div>
      )}
      
      {error && (
        <div className="mt-2 text-sm text-red-600">
          Error: {error}
        </div>
      )}
    </div>
  );
};

export default ApiTest;
