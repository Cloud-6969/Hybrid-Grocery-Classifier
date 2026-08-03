import { useState, useRef } from 'react';
import { Upload, Sparkles, Loader2, X } from 'lucide-react';
import { ResultCard } from './ResultCard';

export function ClassifierCard() {
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [productText, setProductText] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const [result, setResult] = useState<{
    product: string;
    category: string;
    confidence: number;
    source: string;
    image?: string | null;
  } | null>(null);

  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFile = (file: File) => {
    if (!file.type.startsWith('image/')) {
      setError(`"${file.name}" is not an image file.`);
      if (fileInputRef.current) fileInputRef.current.value = '';
      return;
    }

    setError(null);
    const reader = new FileReader();
    reader.onload = (e) => setImagePreview(e.target?.result as string);
    reader.onerror = () => setError(`Could not read "${file.name}".`);
    reader.readAsDataURL(file);
  };

  const removeImage = () => {
    setImagePreview(null);
    setError(null);
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  const handleClassify = async () => {
    setLoading(true);
    setResult(null);
    setError(null);

    try {
      let response;

      if (fileInputRef.current?.files?.[0]) {
        const formData = new FormData();
        formData.append('image', fileInputRef.current.files[0]);

        response = await fetch('http://127.0.0.1:8000/classify', {
          method: 'POST',
          body: formData,
        });
      } else {
        const formData = new FormData();
        formData.append('query', productText);

        response = await fetch('http://127.0.0.1:8000/classify-text', {
          method: 'POST',
          body: formData,
        });
      }

      if (!response.ok) {
        let detail = '';
        try {
          detail = (await response.json())?.detail ?? '';
        } catch {
          detail = await response.text();
        }
        throw new Error(
          detail || `Request failed with status ${response.status}`
        );
      }

      const data = await response.json();

      setResult({
        product: data.product,
        category: data.category,
        confidence: Math.round(data.confidence * 100),
        source: data.source,
        image: data.image || null
      });
    } catch (err) {
      console.error('Classification request failed', err);
      setError(
        err instanceof Error
          ? err.message
          : 'Could not reach the classifier backend.'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white rounded-2xl shadow-lg border p-8 mb-8">
        <h2 className="text-2xl font-semibold text-center mb-6">
          Grocery Product Classifier
        </h2>

        {/* IMAGE BOX */}
        <div
          className="relative w-full aspect-square border-2 border-dashed rounded-xl mb-6 cursor-pointer overflow-hidden"
          onClick={() => fileInputRef.current?.click()}
        >
          <input
            ref={fileInputRef}
            type="file"
            hidden
            accept="image/*"
            onChange={(e) => e.target.files && handleFile(e.target.files[0])}
          />

          {imagePreview && (
            <button
              onClick={(e) => {
                e.stopPropagation();
                removeImage();
              }}
              className="absolute top-3 right-3 bg-white rounded-full p-1 shadow"
            >
              <X className="w-4 h-4 text-red-500" />
            </button>
          )}

          <div className="w-full h-full flex items-center justify-center">
            {imagePreview ? (
              <img src={imagePreview} className="max-h-full object-contain p-6" />
            ) : (
              <div className="text-gray-500 text-center">
                <Upload className="mx-auto mb-2" />
                Upload product image (optional)
              </div>
            )}
          </div>
        </div>

        <input
          value={productText}
          onChange={(e) => setProductText(e.target.value)}
          placeholder="e.g. chicken masala, milk, potato"
          className="w-full border px-4 py-3 rounded-lg mb-4"
        />

        <button
          onClick={handleClassify}
          disabled={loading || (!imagePreview && !productText)}
          className="w-full bg-gradient-to-r from-green-500 to-blue-500 text-white py-3 rounded-lg"
        >
          {loading ? <Loader2 className="animate-spin mx-auto" /> : 'Classify'}
        </button>
      </div>

      {error && (
        <div
          role="alert"
          className="bg-red-50 border border-red-200 text-red-700 rounded-xl px-4 py-3 mb-8"
        >
          {error}
        </div>
      )}

      {result && <ResultCard result={result} />}
    </div>
  );
}
