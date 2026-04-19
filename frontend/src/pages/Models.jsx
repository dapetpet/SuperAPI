import React, { useState } from 'react';
import { Plus, Edit2, Trash2, Cpu } from 'lucide-react';

const initialModels = [
  { id: 1, name: 'gpt-4-turbo', provider: 'OpenAI', type: 'chat', contextWindow: '128k' },
  { id: 2, name: 'claude-3-opus-20240229', provider: 'Anthropic', type: 'chat', contextWindow: '200k' },
  { id: 3, name: 'text-embedding-3-large', provider: 'OpenAI', type: 'embedding', contextWindow: '8k' },
  { id: 4, name: 'gemini-1.5-pro', provider: 'Google Vertex AI', type: 'chat', contextWindow: '1m' },
];

export default function Models() {
  const [models, setModels] = useState(initialModels);

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-bold leading-7 text-gray-900 sm:truncate sm:text-3xl sm:tracking-tight">
          Models
        </h2>
        <button className="inline-flex items-center rounded-md bg-primary-600 px-3 py-2 text-sm font-semibold text-white shadow-sm hover:bg-primary-500">
          <Plus className="-ml-0.5 mr-1.5 h-5 w-5" aria-hidden="true" />
          Add Model
        </button>
      </div>

      <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {models.map((model) => (
          <div key={model.id} className="bg-white overflow-hidden shadow rounded-lg border border-gray-100 flex flex-col">
            <div className="px-4 py-5 sm:p-6 flex-1">
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center space-x-3">
                  <div className="flex-shrink-0 bg-primary-50 p-2 rounded-lg">
                    <Cpu className="h-6 w-6 text-primary-600" aria-hidden="true" />
                  </div>
                  <h3 className="text-lg font-medium text-gray-900 truncate">{model.name}</h3>
                </div>
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium capitalize ${
                  model.type === 'chat' ? 'bg-blue-100 text-blue-800' : 'bg-purple-100 text-purple-800'
                }`}>
                  {model.type}
                </span>
              </div>
              <dl className="grid grid-cols-1 gap-x-4 gap-y-4 sm:grid-cols-2">
                <div className="sm:col-span-1">
                  <dt className="text-sm font-medium text-gray-500">Provider</dt>
                  <dd className="mt-1 text-sm text-gray-900">{model.provider}</dd>
                </div>
                <div className="sm:col-span-1">
                  <dt className="text-sm font-medium text-gray-500">Context Window</dt>
                  <dd className="mt-1 text-sm text-gray-900">{model.contextWindow}</dd>
                </div>
              </dl>
            </div>
            <div className="bg-gray-50 px-4 py-4 sm:px-6 flex justify-end space-x-3 border-t border-gray-100">
              <button className="text-gray-400 hover:text-primary-600 transition-colors">
                <Edit2 className="h-4 w-4" />
              </button>
              <button className="text-gray-400 hover:text-red-600 transition-colors">
                <Trash2 className="h-4 w-4" />
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
