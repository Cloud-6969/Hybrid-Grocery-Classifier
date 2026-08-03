export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000';

export interface ClassificationResult {
  product: string;
  category: string;
  confidence: number;
  source: string;
  image?: string | null;
}

export function apiUrl(path: string): string {
  return `${API_BASE_URL}${path}`;
}

async function postForm(path: string, field: string, value: string | File) {
  const formData = new FormData();
  formData.append(field, value);

  const response = await fetch(apiUrl(path), {
    method: 'POST',
    body: formData,
  });

  const data = await response.json();

  return {
    product: data.product,
    category: data.category,
    confidence: Math.round(data.confidence * 100),
    source: data.source,
    image: data.image || null,
  } as ClassificationResult;
}

export function classifyImage(file: File): Promise<ClassificationResult> {
  return postForm('/classify', 'image', file);
}

export function classifyText(query: string): Promise<ClassificationResult> {
  return postForm('/classify-text', 'query', query);
}
