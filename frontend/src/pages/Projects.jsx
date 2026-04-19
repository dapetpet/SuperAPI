import React, { useState } from 'react';
import { Plus, Key, Copy, CheckCircle2, MoreVertical } from 'lucide-react';

const initialProjects = [
  { id: 1, name: 'Production App', apiKey: 'gw-prod-8f92a1b3c4', createdAt: '2023-10-12', status: 'active', requests: '1.2M' },
  { id: 2, name: 'Staging Environment', apiKey: 'gw-stag-7e81b2c3d4', createdAt: '2023-11-05', status: 'active', requests: '45K' },
  { id: 3, name: 'Development - Alice', apiKey: 'gw-dev-6d70c1b2a3', createdAt: '2024-01-20', status: 'revoked', requests: '2.3K' },
];

export default function Projects() {
  const [projects, setProjects] = useState(initialProjects);
  const [copiedKey, setCopiedKey] = useState(null);

  const copyToClipboard = (key) => {
    navigator.clipboard.writeText(key);
    setCopiedKey(key);
    setTimeout(() => setCopiedKey(null), 2000);
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
          Projects & API Keys
        </h2>
        <button className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500">
          <Plus className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
          Create Project
        </button>
      </div>

      <div className="bg-white shadow-sm ring-1 ring-gray-900/5 sm:rounded-xl">
        <table className="min-w-full divide-y divide-gray-200">
          <thead className="bg-gray-50">
            <tr>
              <th scope="col" className="py-3.5 pl-4 pr-3 text-left text-sm font-semibold text-gray-900 sm:pl-6">Project Name</th>
              <th scope="col" className="px-3 py-3.5 text-left text-sm font-semibold text-gray-900">API Key</th>
              <th scope="col" className="px-3 py-3.5 text-left text-sm font-semibold text-gray-900">Status</th>
              <th scope="col" className="px-3 py-3.5 text-left text-sm font-semibold text-gray-900">Total Requests</th>
              <th scope="col" className="px-3 py-3.5 text-left text-sm font-semibold text-gray-900">Created At</th>
              <th scope="col" className="relative py-3.5 pl-3 pr-4 sm:pr-6">
                <span className="sr-only">Actions</span>
              </th>
            </tr>
          </thead>
          <tbody className="divide-y divide-gray-200 bg-white">
            {projects.map((project) => (
              <tr key={project.id}>
                <td className="whitespace-nowrap py-4 pl-4 pr-3 text-sm font-medium text-gray-900 sm:pl-6">
                  {project.name}
                </td>
                <td className="whitespace-nowrap px-3 py-4 text-sm text-gray-500">
                  <div className="flex items-center space-x-2">
                    <span className="font-mono bg-gray-100 px-2 py-1 rounded text-xs border border-gray-200">
                      {project.status === 'revoked' ? '••••••••••••••••' : project.apiKey}
                    </span>
                    {project.status !== 'revoked' && (
                      <button 
                        onClick={() => copyToClipboard(project.apiKey)}
                        className="text-gray-400 hover:text-gray-600 transition-colors focus:outline-none"
                      >
                        {copiedKey === project.apiKey ? (
                          <CheckCircle2 className="h-4 w-4 text-green-500" />
                        ) : (
                          <Copy className="h-4 w-4" />
                        )}
                      </button>
                    )}
                  </div>
                </td>
                <td className="whitespace-nowrap px-3 py-4 text-sm text-gray-500">
                  <span className={`inline-flex items-center rounded-md px-2 py-1 text-xs font-medium ring-1 ring-inset ${
                    project.status === 'active' 
                      ? 'bg-green-50 text-green-700 ring-green-600/20'
                      : 'bg-gray-50 text-gray-600 ring-gray-500/10'
                  }`}>
                    {project.status}
                  </span>
                </td>
                <td className="whitespace-nowrap px-3 py-4 text-sm text-gray-500">{project.requests}</td>
                <td className="whitespace-nowrap px-3 py-4 text-sm text-gray-500">{project.createdAt}</td>
                <td className="relative whitespace-nowrap py-4 pl-3 pr-4 text-right text-sm font-medium sm:pr-6">
                  <button className="text-gray-400 hover:text-gray-600">
                    <MoreVertical className="h-5 w-5" />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
