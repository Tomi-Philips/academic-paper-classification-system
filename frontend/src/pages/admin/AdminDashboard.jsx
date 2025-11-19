import React from 'react';
import { 
  ChartBarIcon, 
  DocumentTextIcon, 
  UserGroupIcon,
  CpuChipIcon
} from '@heroicons/react/24/outline';

const AdminDashboard = () => {
  // Mock data - will be replaced with API calls
  const stats = [
    { name: 'Total Submissions', value: '1,234', icon: DocumentTextIcon, change: '+12%' },
    { name: 'Active Users', value: '89', icon: UserGroupIcon, change: '+5%' },
    { name: 'Model Accuracy', value: '94.2%', icon: CpuChipIcon, change: '+0.3%' },
    { name: 'Feedback Received', value: '456', icon: ChartBarIcon, change: '+18%' },
  ];

  const disciplineStats = [
    { discipline: 'Computer Science', count: 345, percentage: 28 },
    { discipline: 'Physics', count: 234, percentage: 19 },
    { discipline: 'Mathematics', count: 189, percentage: 15 },
    { discipline: 'Biology', count: 156, percentage: 13 },
    { discipline: 'Engineering', count: 134, percentage: 11 },
    { discipline: 'Chemistry', count: 98, percentage: 8 },
    { discipline: 'Others', count: 78, percentage: 6 },
  ];

  return (
    <div className="page-container">
      <div className="content-container">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">Admin Dashboard</h1>
          <p className="mt-2 text-gray-600">
            Monitor system performance, user activity, and model metrics.
          </p>
        </div>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4 mb-8">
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
                    <dd className="flex items-baseline">
                      <div className="text-2xl font-semibold text-gray-900">
                        {stat.value}
                      </div>
                      <div className="ml-2 flex items-baseline text-sm font-semibold text-green-600">
                        {stat.change}
                      </div>
                    </dd>
                  </dl>
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Discipline Distribution */}
          <div className="card">
            <h3 className="text-lg font-medium text-gray-900 mb-4">
              Discipline Distribution
            </h3>
            <div className="space-y-3">
              {disciplineStats.map((item) => (
                <div key={item.discipline} className="flex items-center justify-between">
                  <div className="flex-1">
                    <div className="flex items-center justify-between mb-1">
                      <span className="text-sm font-medium text-gray-900">
                        {item.discipline}
                      </span>
                      <span className="text-sm text-gray-500">
                        {item.count} ({item.percentage}%)
                      </span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div
                        className="bg-primary-600 h-2 rounded-full"
                        style={{ width: `${item.percentage}%` }}
                      ></div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Recent Activity */}
          <div className="card">
            <h3 className="text-lg font-medium text-gray-900 mb-4">
              Recent Activity
            </h3>
            <div className="space-y-3">
              <div className="flex items-center space-x-3">
                <div className="flex-shrink-0">
                  <div className="h-2 w-2 bg-green-400 rounded-full"></div>
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm text-gray-900">
                    New paper submitted: "Machine Learning in Healthcare"
                  </p>
                  <p className="text-xs text-gray-500">2 minutes ago</p>
                </div>
              </div>
              <div className="flex items-center space-x-3">
                <div className="flex-shrink-0">
                  <div className="h-2 w-2 bg-blue-400 rounded-full"></div>
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm text-gray-900">
                    User feedback received for submission #1234
                  </p>
                  <p className="text-xs text-gray-500">5 minutes ago</p>
                </div>
              </div>
              <div className="flex items-center space-x-3">
                <div className="flex-shrink-0">
                  <div className="h-2 w-2 bg-yellow-400 rounded-full"></div>
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm text-gray-900">
                    Model retrained with new feedback data
                  </p>
                  <p className="text-xs text-gray-500">1 hour ago</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Model Performance */}
        <div className="card mt-8">
          <h3 className="text-lg font-medium text-gray-900 mb-4">
            Model Performance Metrics
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-primary-600">94.2%</div>
              <div className="text-sm text-gray-500">Overall Accuracy</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-primary-600">91.8%</div>
              <div className="text-sm text-gray-500">Macro F1-Score</div>
            </div>
            <div className="text-center">
              <div className="text-2xl font-bold text-primary-600">1,234</div>
              <div className="text-sm text-gray-500">Total Predictions</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default AdminDashboard;
