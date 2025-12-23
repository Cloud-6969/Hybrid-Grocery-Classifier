import { GraduationCap } from 'lucide-react';

export function Footer() {
  return (
    <footer className="bg-gradient-to-r from-green-50 to-blue-50 border-t border-gray-100 mt-20">
      <div className="container mx-auto px-4 py-8 max-w-6xl">
        <div className="flex items-center justify-center gap-2 text-gray-600">
          <GraduationCap className="w-5 h-5 text-green-600" />
          <span>Internship Project – AI & ML</span>
        </div>
      </div>
    </footer>
  );
}
