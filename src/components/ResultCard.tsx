import {
  CheckCircle,
  Milk,
  Apple,
  Leaf,
  Croissant,
  Coffee,
  Cookie,
  IceCream,
  Box
} from 'lucide-react';
import { API_BASE_URL } from '../config';

interface ResultCardProps {
  result: {
    product: string;
    category: string;
    confidence: number;
    source: string;
    image?: string | null;
  };
}

export function ResultCard({ result }: ResultCardProps) {
  return (
    <div className="bg-gradient-to-br from-green-50 to-blue-50 rounded-2xl shadow-lg p-8">
      {result.image && (
        <div className="mb-6 flex justify-center">
          <img
            src={`${API_BASE_URL}${result.image}`}
            alt={result.product}
            className="w-40 h-40 object-contain bg-white rounded-lg border"
          />
        </div>
      )}

      <h3 className="text-xl font-semibold mb-2">{result.product}</h3>
      <p>Category: <strong>{result.category}</strong></p>
      <p>Confidence: {result.confidence}%</p>
      <p className="text-sm text-gray-500">Source: {result.source}</p>
    </div>
  );
}
