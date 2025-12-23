import { Navigation } from './components/Navigation';
import { ClassifierCard } from './components/ClassifierCard';
import { HowItWorks } from './components/HowItWorks';
import { Footer } from './components/Footer';
import BackendTest from './components/BackendTest';

export default function App() {
  return (
    <div className="min-h-screen bg-white">
      <Navigation />

      <main className="container mx-auto px-4 py-12 max-w-6xl">
        {/* 🔗 Backend connection test */}
        <div className="mb-6">
          <BackendTest />
        </div>

        {/* 🧠 Main classifier UI */}
        <ClassifierCard />
        <HowItWorks />
      </main>

      <Footer />
    </div>
  );
}
