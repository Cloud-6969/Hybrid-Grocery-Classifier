import { Brain } from 'lucide-react';

export function Navigation() {
  return (
    <nav className="bg-white border-b border-gray-100 shadow-sm">
      <div className="container mx-auto px-4 py-4 max-w-6xl">
        <div className="flex items-center gap-3">
          <div className="bg-gradient-to-br from-green-400 to-blue-400 p-2 rounded-lg">
            <Brain className="w-6 h-6 text-white" />
          </div>
          <h1 className="text-gray-800">AI-Powered Retail Product Classifier</h1>
        </div>
      </div>
    </nav>
  );
}
