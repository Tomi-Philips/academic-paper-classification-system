import React, { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../contexts/AuthContext";
import { apiService } from "../services/api";
import ApiTest from "../components/ui/ApiTest";
import {
  DocumentTextIcon,
  ClockIcon,
  ChartBarIcon,
  PlusIcon,
} from "@heroicons/react/24/outline";

const Dashboard = () => {
  const { currentUser } = useAuth();

  const [stats, setStats] = useState([
    { name: "Total Submissions", value: "0", icon: DocumentTextIcon },
    { name: "This Month", value: "0", icon: ClockIcon },
    { name: "Model Accuracy", value: "84.9%", icon: ChartBarIcon },
  ]);
  const [recentActivity, setRecentActivity] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        // Test API connection
        const connectionTest = await apiService.testConnection();
        if (connectionTest.success) {
          console.log("API connected successfully");
        }

        // Try to fetch user history
        try {
          const historyResponse = await apiService.getUserHistory(10);
          const historyData = historyResponse.data;
          const history = historyData.history || [];
          setRecentActivity(history);

          // Update stats based on history
          setStats((prev) =>
            prev.map((stat) => {
              if (stat.name === "Total Submissions") {
                return { ...stat, value: history.length.toString() };
              }
              return stat;
            })
          );
        } catch (error) {
          console.log(
            "History fetch failed (expected for demo):",
            error.message
          );
          // Set empty history on error
          setRecentActivity([]);
        }
      } catch (error) {
        console.error("Dashboard data fetch failed:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  return (
    <div className="page-container">
      <div className="content-container">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Welcome back, {currentUser?.displayName || "User"}!
          </h1>
          <p className="mt-2 text-gray-600">
            Here's an overview of your paper classification activity.
          </p>
        </div>

        {/* API Status */}
        <ApiTest />

        {/* Stats */}
        <div className="grid grid-cols-1 gap-5 sm:grid-cols-3 mb-8">
          {stats.map((stat) => (
            <div key={stat.name} className="card">
              <div className="flex items-center">
                <div className="flex-shrink-0">
                  <stat.icon className="h-8 w-8 text-primary-600" />
                </div>
                <div className="ml-5 w-0 flex-1">
                  <dl>
                    <dt className="text-sm font-medium text-gray-500 truncate">
                      {stat.name}
                    </dt>
                    <dd className="text-lg font-medium text-gray-900">
                      {stat.value}
                    </dd>
                  </dl>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
          <div className="card">
            <h3 className="text-lg font-medium text-gray-900 mb-4">
              Quick Actions
            </h3>
            <div className="space-y-3">
              <Link
                to="/submit"
                className="flex items-center p-3 bg-primary-50 rounded-lg hover:bg-primary-100 transition-colors"
              >
                <PlusIcon className="h-5 w-5 text-primary-600 mr-3" />
                <span className="text-primary-700 font-medium">
                  Submit New Paper
                </span>
              </Link>
              <Link
                to="/history"
                className="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors"
              >
                <ClockIcon className="h-5 w-5 text-gray-600 mr-3" />
                <span className="text-gray-700 font-medium">View History</span>
              </Link>
            </div>
          </div>

          <div className="card">
            <h3 className="text-lg font-medium text-gray-900 mb-4">
              Recent Activity
            </h3>
            <div className="space-y-3">
              <div className="text-sm text-gray-500">
                No recent submissions.
                <Link
                  to="/submit"
                  className="text-primary-600 hover:text-primary-500 ml-1"
                >
                  Submit your first paper
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
