import React, { useState, useEffect } from "react";
import { useParams, Link } from "react-router-dom";
import { CheckCircleIcon, ChartBarIcon, ExclamationTriangleIcon } from "@heroicons/react/24/outline";
import { apiService } from "../services/api";

const Results = () => {
  const { submissionId } = useParams();

  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchResults = async () => {
      try {
        setLoading(true);
        setError(null);

        // First, try to get results from sessionStorage
        const storedResults = sessionStorage.getItem("predictionResults");
        if (storedResults) {
          const parsedResults = JSON.parse(storedResults);
          if (parsedResults.submissionId === submissionId) {
            // Transform data to match expected format
            const transformedResults = {
              title: parsedResults.title,
              abstract: parsedResults.abstract,
              predicted_discipline: parsedResults.predicted_discipline,
              confidence: parsedResults.confidence,
              all_predictions: parsedResults.all_predictions || {},
              features: parsedResults.top_features || [],
            };
            setResults(transformedResults);
            setLoading(false);
            return;
          }
        }

        // If not in sessionStorage, fetch from API
        try {
          const response = await fetch(`http://localhost:8000/api/results/${submissionId}`);
          if (response.ok) {
            const data = await response.json();
            // Transform API data to match expected format
            const transformedResults = {
              title: data.title,
              abstract: data.abstract,
              predicted_discipline: data.predicted_discipline,
              confidence: data.confidence,
              all_predictions: data.all_predictions || {},
              features: data.top_features || [],
            };
            setResults(transformedResults);
          } else if (response.status === 404) {
            setError("Results not found. This submission may have expired.");
          } else {
            setError("Failed to load results. Please try again.");
          }
        } catch (apiError) {
          console.error("API fetch error:", apiError);
          setError("Unable to connect to the server. Please check if the backend is running.");
        }

      } catch (err) {
        console.error("Results fetch error:", err);
        setError("An unexpected error occurred while loading results.");
      } finally {
        setLoading(false);
      }
    };

    if (submissionId) {
      fetchResults();
    } else {
      setLoading(false);
      setError("No submission ID provided.");
    }
  }, [submissionId]);

  if (loading) {
    return (
      <div className="page-container">
        <div className="content-container max-w-4xl">
          <div className="flex justify-center items-center py-12">
            <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
          </div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="page-container">
        <div className="content-container max-w-4xl">
          <div className="text-center py-12">
            <ExclamationTriangleIcon className="mx-auto h-12 w-12 text-red-400 mb-4" />
            <h1 className="text-2xl font-bold text-gray-900 mb-4">
              Results Not Found</h1>
            <p className="text-gray-600 mb-6">{error}</p>
            <div className="space-x-4">
              <Link
                to="/"
                className="btn-primary"
              >
                Submit New Paper
              </Link>
              <Link
                to="/history"
                className="btn-secondary"
              >
                View History
              </Link>
            </div>
          </div>
        </div>
      </div>
    );
  }

  if (!results) {
    return (
      <div className="page-container">
        <div className="content-container max-w-4xl">
          <div className="text-center py-12">
            <h1 className="text-2xl font-bold text-gray-900 mb-4">
              Results Not Found
            </h1>
            <p className="text-gray-600 mb-6">
              The prediction results could not be found.
            </p>
            <Link to="/submit" className="btn-primary">
              Submit New Paper
            </Link>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="page-container">
      <div className="content-container max-w-4xl">
        <div className="mb-8">
          <div className="flex items-center mb-4">
            <CheckCircleIcon className="h-8 w-8 text-green-500 mr-3" />
            <h1 className="text-3xl font-bold text-gray-900">
              Classification Results
            </h1>
          </div>
          <p className="text-gray-600">
            Your paper has been successfully classified. Here are the results:
          </p>
        </div>

        {/* Paper Information */}
        <div className="card mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">
            Paper Information
          </h2>
          <div className="space-y-3">
            <div>
              <h3 className="text-sm font-medium text-gray-700">Title</h3>
              <p className="text-gray-900">{results.title}</p>
            </div>
            <div>
              <h3 className="text-sm font-medium text-gray-700">Abstract</h3>
              <p className="text-gray-900 text-sm">{results.abstract}</p>
            </div>
          </div>
        </div>

        {/* Main Prediction */}
        <div className="card mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">
            <CheckCircleIcon className="h-6 w-6 inline mr-2 text-green-500" />
            Primary Classification
          </h2>
          <div className="bg-green-50 border border-green-200 rounded-lg p-4">
            <div className="flex items-center justify-between">
              <span className="text-lg font-semibold text-green-800">
                {results.predicted_discipline}
              </span>
              <span className="text-lg font-bold text-green-600">
                {(results.confidence * 100).toFixed(1)}%
              </span>
            </div>
            <div className="w-full bg-green-200 rounded-full h-3 mt-2">
              <div
                className="h-3 rounded-full bg-green-500"
                style={{ width: `${results.confidence * 100}%` }}
              ></div>
            </div>
          </div>
        </div>

        {/* All Predictions */}
        <div className="card mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">
            <ChartBarIcon className="h-6 w-6 inline mr-2" />
            All Discipline Predictions
          </h2>
          <div className="space-y-3">
            {Object.entries(results.all_predictions || {})
              .sort(([, a], [, b]) => b - a)
              .map(([discipline, confidence], index) => (
                <div
                  key={discipline}
                  className="flex items-center justify-between"
                >
                  <div className="flex-1">
                    <div className="flex items-center justify-between mb-1">
                      <span className="text-sm font-medium text-gray-900">
                        {discipline}
                      </span>
                      <span className="text-sm text-gray-500">
                        {(confidence * 100).toFixed(1)}%
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div
                        className={`h-2 rounded-full ${
                          index === 0 ? "bg-primary-600" : "bg-gray-400"
                        }`}
                        style={{ width: `${confidence * 100}%` }}
                      ></div>
                    </div>
                  </div>
                </div>
              ))}
          </div>
        </div>

        {/* Keywords Detected */}
        <div className="card mb-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">
            Keywords Detected in Your Paper
          </h2>
          <p className="text-gray-600 mb-4">
            These are the specific academic terms found in your paper that influenced the classification:
          </p>
          <div className="flex flex-wrap gap-2">
            {results.features && results.features.length > 0 ? (
              results.features.map((feature, index) => (
                <span
                  key={index}
                  className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-primary-100 text-primary-800"
                >
                  {feature}
                </span>
              ))
            ) : (
              <span className="text-gray-500 italic">
                No specific academic keywords detected
              </span>
            )}
          </div>
          {results.features && results.features.length > 0 && (
            <p className="text-sm text-gray-500 mt-3">
              Found {results.features.length} relevant keyword{results.features.length !== 1 ? 's' : ''}
              that helped determine the classification
            </p>
          )}
        </div>

        {/* Actions */}
        <div className="flex space-x-4">
          <Link to="/submit" className="btn-primary">
            Submit Another Paper
          </Link>
          <Link to="/history" className="btn-secondary">
            View History
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Results;
