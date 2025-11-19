import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  DocumentTextIcon,
  CloudArrowUpIcon,
} from "@heroicons/react/24/outline";
import { apiService } from "../services/api";

const PaperSubmission = () => {
  const [activeTab, setActiveTab] = useState("text");
  const [formData, setFormData] = useState({
    title: "",
    abstract: "",
  });
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleTextSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await apiService.predictFromText({
        title: formData.title,
        abstract: formData.abstract,
      });

      // Store results in sessionStorage for the results page
      sessionStorage.setItem(
        "predictionResults",
        JSON.stringify({
          submissionId: response.data.submission_id,
          title: formData.title,
          abstract: formData.abstract,
          predicted_discipline: response.data.predicted_discipline,
          confidence: response.data.confidence,
          all_predictions: response.data.all_predictions,
          top_features: response.data.top_features || [],
        })
      );

      // Navigate to results page
      navigate(`/results/${response.data.submission_id}`);
    } catch (error) {
      console.error("Prediction failed:", error);
      setError(
        error.response?.data?.detail ||
          "Failed to classify paper. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleFileSubmit = async (e) => {
    e.preventDefault();
    if (!file) return;

    setLoading(true);
    setError("");

    try {
      const response = await apiService.predictFromFile(file);

      // Store results in sessionStorage for the results page
      sessionStorage.setItem(
        "predictionResults",
        JSON.stringify({
          submissionId: response.data.submission_id,
          title: "PDF Upload",
          abstract: "Extracted from PDF",
          predicted_discipline: response.data.predicted_discipline,
          confidence: response.data.confidence,
          all_predictions: response.data.all_predictions,
          top_features: response.data.top_features || [],
        })
      );

      // Navigate to results page
      navigate(`/results/${response.data.submission_id}`);
    } catch (error) {
      console.error("PDF prediction failed:", error);
      setError(
        error.response?.data?.detail ||
          "Failed to process PDF. Please try again."
      );
    } finally {
      setLoading(false);
    }
  };

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    if (selectedFile && selectedFile.type === "application/pdf") {
      setFile(selectedFile);
    } else {
      alert("Please select a PDF file");
    }
  };

  return (
    <div className="page-container">
      <div className="content-container max-w-4xl">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Submit Paper for Classification
          </h1>
          <p className="mt-2 text-gray-600">
            Submit your academic paper either by entering the title and abstract
            or uploading a PDF file.
          </p>
        </div>

        {/* Error Display */}
        {error && (
          <div className="mb-6 rounded-md bg-red-50 p-4">
            <div className="text-sm text-red-700">{error}</div>
          </div>
        )}

        {/* Tab Navigation */}
        <div className="border-b border-gray-200 mb-6">
          <nav className="-mb-px flex space-x-8">
            <button
              onClick={() => setActiveTab("text")}
              className={`py-2 px-1 border-b-2 font-medium text-sm ${
                activeTab === "text"
                  ? "border-primary-500 text-primary-600"
                  : "border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300"
              }`}
            >
              <DocumentTextIcon className="h-5 w-5 inline mr-2" />
              Text Input
            </button>
            <button
              onClick={() => setActiveTab("file")}
              className={`py-2 px-1 border-b-2 font-medium text-sm ${
                activeTab === "file"
                  ? "border-primary-500 text-primary-600"
                  : "border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300"
              }`}
            >
              <CloudArrowUpIcon className="h-5 w-5 inline mr-2" />
              PDF Upload
            </button>
          </nav>
        </div>

        {/* Text Input Tab */}
        {activeTab === "text" && (
          <div className="card">
            <form onSubmit={handleTextSubmit} className="space-y-6">
              <div>
                <label
                  htmlFor="title"
                  className="block text-sm font-medium text-gray-700"
                >
                  Paper Title *
                </label>
                <input
                  type="text"
                  id="title"
                  required
                  className="mt-1 input-field"
                  placeholder="Enter the paper title"
                  value={formData.title}
                  onChange={(e) =>
                    setFormData({ ...formData, title: e.target.value })
                  }
                />
              </div>

              <div>
                <label
                  htmlFor="abstract"
                  className="block text-sm font-medium text-gray-700"
                >
                  Abstract *
                </label>
                <textarea
                  id="abstract"
                  rows={8}
                  required
                  className="mt-1 input-field"
                  placeholder="Enter the paper abstract"
                  value={formData.abstract}
                  onChange={(e) =>
                    setFormData({ ...formData, abstract: e.target.value })
                  }
                />
                <p className="mt-1 text-sm text-gray-500">
                  Provide the complete abstract for better classification
                  accuracy.
                </p>
              </div>

              <div className="flex justify-end">
                <button
                  type="submit"
                  disabled={loading || !formData.title || !formData.abstract}
                  className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {loading ? (
                    <div className="flex items-center">
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                      Classifying...
                    </div>
                  ) : (
                    "Classify Paper"
                  )}
                </button>
              </div>
            </form>
          </div>
        )}

        {/* File Upload Tab */}
        {activeTab === "file" && (
          <div className="card">
            <form onSubmit={handleFileSubmit} className="space-y-6">
              <div>
                <label className="block text-sm font-medium text-gray-700">
                  Upload PDF File *
                </label>
                <div className="mt-1 flex justify-center px-6 pt-5 pb-6 border-2 border-gray-300 border-dashed rounded-md">
                  <div className="space-y-1 text-center">
                    <CloudArrowUpIcon className="mx-auto h-12 w-12 text-gray-400" />
                    <div className="flex text-sm text-gray-600">
                      <label
                        htmlFor="file-upload"
                        className="relative cursor-pointer bg-white rounded-md font-medium text-primary-600 hover:text-primary-500 focus-within:outline-none focus-within:ring-2 focus-within:ring-offset-2 focus-within:ring-primary-500"
                      >
                        <span>Upload a file</span>
                        <input
                          id="file-upload"
                          name="file-upload"
                          type="file"
                          accept=".pdf"
                          className="sr-only"
                          onChange={handleFileChange}
                        />
                      </label>
                      <p className="pl-1">or drag and drop</p>
                    </div>
                    <p className="text-xs text-gray-500">PDF up to 10MB</p>
                  </div>
                </div>
                {file && (
                  <div className="mt-2 text-sm text-gray-600">
                    Selected: {file.name} (
                    {(file.size / 1024 / 1024).toFixed(2)} MB)
                  </div>
                )}
              </div>

              <div className="flex justify-end">
                <button
                  type="submit"
                  disabled={loading || !file}
                  className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {loading ? (
                    <div className="flex items-center">
                      <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
                      Processing PDF...
                    </div>
                  ) : (
                    "Classify Paper"
                  )}
                </button>
              </div>
            </form>
          </div>
        )}
      </div>
    </div>
  );
};

export default PaperSubmission;
