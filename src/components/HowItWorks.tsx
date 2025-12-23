import { Upload, Brain, Tag } from 'lucide-react';

export function HowItWorks() {
  const steps = [
    {
      icon: Upload,
      title: 'Upload',
      description: 'Upload a product image or enter product details',
      color: 'from-green-400 to-green-500',
    },
    {
      icon: Brain,
      title: 'Analyze',
      description: 'Our AI model processes and analyzes the product',
      color: 'from-blue-400 to-blue-500',
    },
    {
      icon: Tag,
      title: 'Classify',
      description: 'Get accurate category predictions with confidence scores',
      color: 'from-green-500 to-blue-500',
    },
  ];

  return (
    <div className="mt-20 mb-12">
      <div className="text-center mb-12">
        <h2 className="text-gray-800 mb-3">How It Works</h2>
        <p className="text-gray-500 max-w-2xl mx-auto">
          Our AI-powered classifier uses advanced machine learning to accurately categorize grocery products in three simple steps
        </p>
      </div>

      <div className="grid md:grid-cols-3 gap-8">
        {steps.map((step, index) => (
          <div key={index} className="text-center">
            <div className="relative mb-6">
              <div className={`bg-gradient-to-br ${step.color} w-16 h-16 rounded-2xl flex items-center justify-center mx-auto shadow-lg`}>
                <step.icon className="w-8 h-8 text-white" />
              </div>
              <div className="absolute -top-2 -right-2 bg-white border-2 border-gray-100 rounded-full w-8 h-8 flex items-center justify-center text-gray-600 mx-auto" style={{ left: 'calc(50% + 16px)' }}>
                {index + 1}
              </div>
            </div>
            <h3 className="text-gray-800 mb-2">{step.title}</h3>
            <p className="text-gray-500">{step.description}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
