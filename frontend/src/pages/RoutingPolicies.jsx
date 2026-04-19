import React, { useState } from 'react';
import { Plus, ArrowRight, Save } from 'lucide-react';

const initialPolicies = [
  { 
    id: 1, 
    name: 'Production Chat Fallback', 
    sourceModel: 'gpt-4-turbo',
    type: 'fallback',
    targets: ['claude-3-opus-20240229', 'gemini-1.5-pro'],
    enabled: true
  },
  { 
    id: 2, 
    name: 'Cost-Effective Load Balancing', 
    sourceModel: 'gpt-3.5-turbo',
    type: 'load-balance',
    targets: ['claude-3-haiku-20240307', 'llama-3-8b-instruct'],
    enabled: false
  }
];

export default function RoutingPolicies() {
  const [policies, setPolicies] = useState(initialPolicies);

  const togglePolicy = (id) => {
    setPolicies(policies.map(p => p.id === id ? { ...p, enabled: !p.enabled } : p));
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
          Routing Policies
        </h2>
        <button className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500">
          <Plus className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
          Create Policy
        </button>
      </div>

      <div className="grid grid-cols-1 gap-6">
        {policies.map((policy) => (
          <div key={policy.id} className="bg-white overflow-hidden shadow rounded-lg border border-gray-100">
            <div className="px-4 py-5 sm:p-6">
              <div className="flex items-center justify-between mb-4">
                <div className="flex flex-col">
                  <h3 className="text-lg font-medium text-gray-900">{policy.name}</h3>
                  <span className="text-sm text-gray-500 capitalize">{policy.type} Strategy</span>
                </div>
                <button
                  type="button"
                  onClick={() => togglePolicy(policy.id)}
                  className={`relative inline-flex h-6 w-11 flex-shrink-0 cursor-pointer rounded-full border-2 border-transparent transition-colors duration-200 ease-in-out focus:outline-none focus:ring-2 focus:ring-primary-600 focus:ring-offset-2 ${
                    policy.enabled ? 'bg-primary-600' : 'bg-gray-200'
                  }`}
                  role="switch"
                  aria-checked={policy.enabled}
                >
                  <span
                    aria-hidden="true"
                    className={`pointer-events-none inline-block h-5 w-5 transform rounded-full bg-white shadow ring-0 transition duration-200 ease-in-out ${
                      policy.enabled ? 'translate-x-5' : 'translate-x-0'
                    }`}
                  />
                </button>
              </div>

              <div className="mt-6 flex flex-col sm:flex-row items-center space-y-4 sm:space-y-0 sm:space-x-4">
                <div className="bg-gray-50 px-4 py-3 rounded-lg border border-gray-200 w-full sm:w-auto flex-1">
                  <span className="block text-xs font-medium text-gray-500 uppercase tracking-wider mb-1">Incoming Request</span>
                  <span className="text-sm font-semibold text-gray-900">{policy.sourceModel}</span>
                </div>

                <div className="flex-shrink-0 text-gray-400 rotate-90 sm:rotate-0">
                  <ArrowRight className="h-6 w-6" />
                </div>

                <div className="bg-primary-50 px-4 py-3 rounded-lg border border-primary-100 w-full sm:w-auto flex-[2]">
                  <span className="block text-xs font-medium text-primary-600 uppercase tracking-wider mb-2">
                    {policy.type === 'fallback' ? 'Fallback Sequence' : 'Load Balanced Targets'}
                  </span>
                  <div className="flex flex-wrap gap-2">
                    {policy.targets.map((target, idx) => (
                      <div key={target} className="flex items-center space-x-2">
                        <span className="inline-flex items-center px-2.5 py-0.5 rounded-md text-sm font-medium bg-white text-gray-800 border border-gray-200 shadow-sm">
                          {target}
                        </span>
                        {idx < policy.targets.length - 1 && policy.type === 'fallback' && (
                          <span className="text-gray-400 text-sm">then</span>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
            <div className="bg-gray-50 px-4 py-3 sm:px-6 flex justify-end space-x-3 border-t border-gray-100">
              <button className="text-sm font-medium text-gray-600 hover:text-gray-900 transition-colors">
                Edit Configuration
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
