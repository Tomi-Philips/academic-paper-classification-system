import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { ClockIcon, DocumentTextIcon, ExclamationTriangleIcon } from '@heroicons/react/24/outline';
import { apiService } from '../services/api';

const History = () => {
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchHistory();
  }, []);

  const fetchHistory = async () => {
    try {
      setLoading(true);
      setError(null);

      const response = await apiService.getUserHistory(50);

      // Transform the data to match the expected format
      const transformedHistory = response.data.history.map(item => ({
        id: item.submission_id,
        title: item.title,
        abstract: item.abstract,
        predictions: [item.predicted_discipline, ...Object.keys(item.all_predictions || {})
          .filter(key => key !== item.predicted_discipline)
          .sort((a, b) => (item.all_predictions[b] || 0) - (item.all_predictions[a] || 0))
          .slice(0, 2)],
        confidence: item.confidence,
        submittedAt: item.submitted_at,
        feedbackGiven: item.feedback_given || false,
        modelUsed: item.model_used,
        allPredictions: item.all_predictions || {}
      }));

      setHistory(transformedHistory);
    } catch (err) {
      console.error('Error fetching history:', err);
      setError('Failed to load submission history. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const formatDate = (dateString) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (loading) {
    return (
      <div className="page-container">
        <div className="content-container">
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900">Submission History</h1>
            <p className="mt-2 text-gray-600">
              View all your previous paper submissions and their classification results.
            </p>
          </div>
          <div className="card text-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto"></div>
            <p className="mt-4 text-gray-600">Loading your submission history...</p>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="page-container">
        <div className="content-container">
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900">Submission History</h1>
            <p className="mt-2 text-gray-600">
              View all your previous paper submissions and their classification results.
            </p>
          </div>
          <div className="card text-center py-12">
            <ExclamationTriangleIcon className="mx-auto h-12 w-12 text-red-400" />
            <h3 className="mt-2 text-sm font-medium text-gray-900">Error Loading History</h3>
            <p className="mt-1 text-sm text-gray-500">{error}</p>
            <div className="mt-6">
              <button
                onClick={fetchHistory}
                className="btn-primary"
              >
                Try Again
              </button>
            </div>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="page-container">
      <div className="content-container">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Submission History</h1>
          <p className="mt-2 text-gray-600">
            View all your previous paper submissions and their classification results.
          </p>
          <div className="mt-4 flex items-center justify-between">
            <p className="text-sm text-gray-500">
              {history.length} submission{history.length !== 1 ? 's' : ''} found
            </p>
            <button
              onClick={fetchHistory}
              className="text-primary-600 hover:text-primary-500 text-sm font-medium"
            >
              Refresh
            </button>
          </div>
        </div>

        {history.length === 0 ? (
          <div className="card text-center py-12">
            <DocumentTextIcon className="mx-auto h-12 w-12 text-gray-400" />
            <h3 className="mt-2 text-sm font-medium text-gray-900">No submissions yet</h3>
            <p className="mt-1 text-sm text-gray-500">
              Get started by submitting your first paper for classification.
            </p>
            <div className="mt-6">
              <Link
                to="/submit"
                className="btn-primary"
              >
                Submit Paper
              </Link>
            </div>
          </div>
        ) : (
          <div className="space-y-6">
            {history.map((submission) => (
              <div key={submission.id} className="card">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <h3 className="text-lg font-medium text-gray-900 mb-2">
                      {submission.title}
                    </h3>
                    <div className="flex items-center text-sm text-gray-500 mb-3">
                      <ClockIcon className="h-4 w-4 mr-1" />
                      {formatDate(submission.submittedAt)}
                    </div>
                    <div className="flex flex-wrap gap-2 mb-3">
                      {submission.predictions.map((prediction, index) => (
                        <span
                          key={index}
                          className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                            index === 0
                              ? 'bg-primary-100 text-primary-800'
                              : 'bg-gray-100 text-gray-800'
                          }`}
                        >
                          {prediction}
                          {index === 0 && (
                            <span className="ml-1 text-primary-600">
                              ({(submission.confidence * 100).toFixed(1)}%)
                            </span>
                          )}
                        </span>
                      ))}
                    </div>
                    <div className="flex items-center space-x-4">
                      <Link
                        to={`/results/${submission.id}`}
                        className="text-primary-600 hover:text-primary-500 text-sm font-medium"
                      >
                        View Details
                      </Link>
                      {!submission.feedbackGiven && (
                        <button className="text-gray-600 hover:text-gray-500 text-sm font-medium">
                          Provide Feedback
                        </button>
                      )}
                    </div>
                  </div>
                  <div className="ml-4">
                    {submission.feedbackGiven ? (
                      <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                        Feedback Given
                      </span>
                    ) : (
                      <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-yellow-100 text-yellow-800">
                        Feedback Pending
                      </span>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default History;
