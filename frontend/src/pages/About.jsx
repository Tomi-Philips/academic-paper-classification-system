import React from "react";
import {
  AcademicCapIcon,
  ChartBarIcon,
  CpuChipIcon,
  DocumentTextIcon,
  BeakerIcon,
  ClockIcon,
  UserGroupIcon,
  GlobeAltIcon,
} from "@heroicons/react/24/outline";

const About = () => {
  return (
    <div className="page-container">
      <div className="content-container max-w-6xl">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">
            About Academic Paper Classifier
          </h1>
          <p className="text-xl text-gray-600 max-w-3xl mx-auto">
            An intelligent system that automatically classifies academic papers
            into their respective disciplines using advanced machine learning
            techniques.
          </p>
        </div>

        {/* Project Overview */}
        <div className="card mb-8">
          <div className="flex items-center mb-6">
            <AcademicCapIcon className="h-8 w-8 text-primary-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-900">Project Overview</h2>
          </div>
          <div className="prose max-w-none">
            <p className="text-gray-700 mb-4">
              The Academic Paper Classification System is a sophisticated machine learning
              application designed to automatically categorize research papers into their
              appropriate academic disciplines. This system helps researchers, librarians,
              and academic institutions efficiently organize and discover relevant literature.
            </p>
            <div className="grid md:grid-cols-2 gap-6 mt-6">
              <div className="bg-blue-50 p-4 rounded-lg">
                <h3 className="font-semibold text-blue-900 mb-2">🎯 Purpose</h3>
                <p className="text-blue-800 text-sm">
                  Streamline academic paper organization and improve research discovery
                  through automated classification.
                </p>
              </div>
              <div className="bg-green-50 p-4 rounded-lg">
                <h3 className="font-semibold text-green-900 mb-2">🚀 Innovation</h3>
                <p className="text-green-800 text-sm">
                  Combines traditional ML with modern web technologies for real-time
                  classification with high accuracy.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Machine Learning Model */}
        <div className="card mb-8">
          <div className="flex items-center mb-6">
            <CpuChipIcon className="h-8 w-8 text-primary-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-900">Machine Learning Model</h2>
          </div>
          <div className="grid lg:grid-cols-2 gap-8">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Model Architecture</h3>
              <div className="space-y-4">
                <div className="border-l-4 border-primary-500 pl-4">
                  <h4 className="font-medium text-gray-900">TF-IDF Vectorization</h4>
                  <p className="text-sm text-gray-600">
                    Converts text into numerical features using Term Frequency-Inverse
                    Document Frequency with 10,000 features.
                  </p>
                </div>
                <div className="border-l-4 border-green-500 pl-4">
                  <h4 className="font-medium text-gray-900">Logistic Regression</h4>
                  <p className="text-sm text-gray-600">
                    Multi-class classifier optimized for text classification with
                    L2 regularization.
                  </p>
                </div>
                <div className="border-l-4 border-blue-500 pl-4">
                  <h4 className="font-medium text-gray-900">SciBERT (Advanced)</h4>
                  <p className="text-sm text-gray-600">
                    Optional transformer-based model pre-trained on scientific literature
                    for enhanced accuracy.
                  </p>
                </div>
              </div>
            </div>
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Performance Metrics</h3>
              <div className="space-y-3">
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Overall Accuracy</span>
                  <span className="text-primary-600 font-bold">84.85%</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Weighted F1-Score</span>
                  <span className="text-green-600 font-bold">85%</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Training Samples</span>
                  <span className="text-blue-600 font-bold">45,703</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Response Time</span>
                  <span className="text-purple-600 font-bold">&lt; 2 seconds</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Training Process */}
        <div className="card mb-8">
          <div className="flex items-center mb-6">
            <BeakerIcon className="h-8 w-8 text-primary-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-900">Training Methodology</h2>
          </div>
          <div className="grid md:grid-cols-3 gap-6">
            <div className="text-center">
              <div className="bg-blue-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                <DocumentTextIcon className="h-8 w-8 text-blue-600" />
              </div>
              <h3 className="font-semibold text-gray-900 mb-2">Data Preprocessing</h3>
              <p className="text-sm text-gray-600">
                Text cleaning, tokenization, and feature extraction from titles and abstracts.
              </p>
            </div>
            <div className="text-center">
              <div className="bg-green-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                <ChartBarIcon className="h-8 w-8 text-green-600" />
              </div>
              <h3 className="font-semibold text-gray-900 mb-2">Model Training</h3>
              <p className="text-sm text-gray-600">
                Cross-validation with hyperparameter tuning for optimal performance.
              </p>
            </div>
            <div className="text-center">
              <div className="bg-purple-100 w-16 h-16 rounded-full flex items-center justify-center mx-auto mb-4">
                <ClockIcon className="h-8 w-8 text-purple-600" />
              </div>
              <h3 className="font-semibold text-gray-900 mb-2">Evaluation</h3>
              <p className="text-sm text-gray-600">
                Rigorous testing on held-out data with multiple evaluation metrics.
              </p>
            </div>
          </div>
        </div>

        {/* Dataset Information */}
        <div className="card mb-8">
          <div className="flex items-center mb-6">
            <GlobeAltIcon className="h-8 w-8 text-primary-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-900">Dataset Information</h2>
          </div>
          <div className="grid lg:grid-cols-2 gap-8">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Data Sources</h3>
              <div className="space-y-3">
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-primary-500 rounded-full mt-2"></div>
                  <div>
                    <p className="font-medium text-gray-900">arXiv Repository</p>
                    <p className="text-sm text-gray-600">
                      Open-access repository of scientific papers across multiple disciplines
                    </p>
                  </div>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-green-500 rounded-full mt-2"></div>
                  <div>
                    <p className="font-medium text-gray-900">Academic Journals</p>
                    <p className="text-sm text-gray-600">
                      Peer-reviewed publications from major academic publishers
                    </p>
                  </div>
                </div>
                <div className="flex items-start space-x-3">
                  <div className="w-2 h-2 bg-blue-500 rounded-full mt-2"></div>
                  <div>
                    <p className="font-medium text-gray-900">Conference Proceedings</p>
                    <p className="text-sm text-gray-600">
                      Papers from international academic conferences and symposiums
                    </p>
                  </div>
                </div>
              </div>
            </div>
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Dataset Statistics</h3>
              <div className="space-y-3">
                <div className="bg-gradient-to-r from-blue-50 to-blue-100 p-4 rounded-lg">
                  <div className="flex justify-between items-center">
                    <span className="font-medium text-blue-900">Total Papers</span>
                    <span className="text-xl font-bold text-blue-700">53,474</span>
                  </div>
                </div>
                <div className="bg-gradient-to-r from-green-50 to-green-100 p-4 rounded-lg">
                  <div className="flex justify-between items-center">
                    <span className="font-medium text-green-900">Training Set</span>
                    <span className="text-xl font-bold text-green-700">45,703</span>
                  </div>
                </div>
                <div className="bg-gradient-to-r from-purple-50 to-purple-100 p-4 rounded-lg">
                  <div className="flex justify-between items-center">
                    <span className="font-medium text-purple-900">Test Set</span>
                    <span className="text-xl font-bold text-purple-700">7,771</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Supported Disciplines */}
        <div className="card mb-8">
          <div className="flex items-center mb-6">
            <UserGroupIcon className="h-8 w-8 text-primary-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-900">Supported Disciplines</h2>
          </div>
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
            {[
              { name: "Computer Science", accuracy: "87%", color: "blue" },
              { name: "Physics", accuracy: "94%", color: "green" },
              { name: "Mathematics", accuracy: "90%", color: "purple" },
              { name: "Biology", accuracy: "81%", color: "red" },
              { name: "Statistics", accuracy: "85%", color: "yellow" },
              { name: "Economics", accuracy: "78%", color: "indigo" },
              { name: "Engineering", accuracy: "83%", color: "pink" },
              { name: "Chemistry", accuracy: "86%", color: "teal" },
            ].map((discipline) => (
              <div
                key={discipline.name}
                className={`bg-${discipline.color}-50 border border-${discipline.color}-200 rounded-lg p-4 text-center`}
              >
                <h3 className={`font-semibold text-${discipline.color}-900 mb-1`}>
                  {discipline.name}
                </h3>
                <p className={`text-sm text-${discipline.color}-700`}>
                  {discipline.accuracy} accuracy
                </p>
              </div>
            ))}
          </div>
        </div>

        {/* Technical Requirements */}
        <div className="card mb-8">
          <div className="flex items-center mb-6">
            <CpuChipIcon className="h-8 w-8 text-primary-600 mr-3" />
            <h2 className="text-2xl font-bold text-gray-900">Technical Requirements</h2>
          </div>
          <div className="grid md:grid-cols-2 gap-8">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">System Requirements</h3>
              <div className="space-y-3">
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Python Version</span>
                  <span className="text-gray-600">3.8+</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Node.js Version</span>
                  <span className="text-gray-600">18+</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Memory (RAM)</span>
                  <span className="text-gray-600">4GB minimum</span>
                </div>
                <div className="flex justify-between items-center p-3 bg-gray-50 rounded">
                  <span className="font-medium">Storage</span>
                  <span className="text-gray-600">2GB free space</span>
                </div>
              </div>
            </div>
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Technology Stack</h3>
              <div className="space-y-3">
                <div className="flex items-center space-x-3">
                  <div className="w-3 h-3 bg-blue-500 rounded-full"></div>
                  <span className="text-gray-700">
                    <strong>Frontend:</strong> React 19, Tailwind CSS, Vite
                  </span>
                </div>
                <div className="flex items-center space-x-3">
                  <div className="w-3 h-3 bg-green-500 rounded-full"></div>
                  <span className="text-gray-700">
                    <strong>Backend:</strong> FastAPI, Python, Uvicorn
                  </span>
                </div>
                <div className="flex items-center space-x-3">
                  <div className="w-3 h-3 bg-purple-500 rounded-full"></div>
                  <span className="text-gray-700">
                    <strong>ML Libraries:</strong> scikit-learn, pandas, numpy
                  </span>
                </div>
                <div className="flex items-center space-x-3">
                  <div className="w-3 h-3 bg-red-500 rounded-full"></div>
                  <span className="text-gray-700">
                    <strong>Database:</strong> Firebase Firestore
                  </span>
                </div>
                <div className="flex items-center space-x-3">
                  <div className="w-3 h-3 bg-yellow-500 rounded-full"></div>
                  <span className="text-gray-700">
                    <strong>Authentication:</strong> Firebase Auth
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Usage Guidelines */}
        <div className="card mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Usage Guidelines</h2>
          <div className="grid md:grid-cols-2 gap-8">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Best Practices</h3>
              <ul className="space-y-2 text-gray-700">
                <li className="flex items-start space-x-2">
                  <span className="text-green-500 mt-1">✓</span>
                  <span>Provide clear, descriptive titles</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span className="text-green-500 mt-1">✓</span>
                  <span>Include comprehensive abstracts (100+ words)</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span className="text-green-500 mt-1">✓</span>
                  <span>Use academic language and terminology</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span className="text-green-500 mt-1">✓</span>
                  <span>Upload PDFs with clear, readable text</span>
                </li>
              </ul>
            </div>
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-4">Limitations</h3>
              <ul className="space-y-2 text-gray-700">
                <li className="flex items-start space-x-2">
                  <span className="text-red-500 mt-1">⚠</span>
                  <span>Works best with English-language papers</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span className="text-red-500 mt-1">⚠</span>
                  <span>May struggle with highly interdisciplinary work</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span className="text-red-500 mt-1">⚠</span>
                  <span>Requires sufficient text content for accuracy</span>
                </li>
                <li className="flex items-start space-x-2">
                  <span className="text-red-500 mt-1">⚠</span>
                  <span>PDF processing limited to text-based documents</span>
                </li>
              </ul>
            </div>
          </div>
        </div>

        {/* Contact & Support */}
        <div className="card">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Contact & Support</h2>
          <div className="bg-gradient-to-r from-primary-50 to-blue-50 p-6 rounded-lg">
            <p className="text-gray-700 mb-4">
              This system was developed as part of academic research in machine learning
              and natural language processing. For questions, feedback, or collaboration
              opportunities, please reach out through the appropriate channels.
            </p>
            <div className="flex flex-wrap gap-4">
              <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-primary-100 text-primary-800">
                Research Project
              </span>
              <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-green-100 text-green-800">
                Open Source
              </span>
              <span className="inline-flex items-center px-3 py-1 rounded-full text-sm font-medium bg-blue-100 text-blue-800">
                Educational Use
              </span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default About;
