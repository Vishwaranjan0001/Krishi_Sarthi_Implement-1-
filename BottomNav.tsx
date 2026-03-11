import React from 'react';
import { PageType } from '../../types';
import { useLanguage } from '../../hooks';

interface BottomNavProps {
  currentPage: PageType;
  onPageChange: (page: PageType) => void;
}

const navItems: { page: PageType; icon: string; labelKey: string }[] = [
  { page: 'dashboard', icon: '🏠', labelKey: 'dashboard' },
  { page: 'weather', icon: '🌤️', labelKey: 'weather' },
  { page: 'crops', icon: '🌾', labelKey: 'crops' },
  { page: 'tasks', icon: '📋', labelKey: 'tasks' },
  { page: 'market', icon: '💰', labelKey: 'market' },
  { page: 'schemes', icon: '🏛️', labelKey: 'schemes' },
  { page: 'contacts', icon: '📞', labelKey: 'contacts' },
  { page: 'ai_advice', icon: '🤖', labelKey: 'ai_advice' },
];

export const BottomNav: React.FC<BottomNavProps> = ({ currentPage, onPageChange }) => {
  const { t } = useLanguage();

  return (
    <nav className="fixed bottom-0 left-0 right-0 bg-white border-t border-gray-200 shadow-lg z-40">
      <div className="grid grid-cols-4 md:grid-cols-8">
        {navItems.map((item) => (
          <button
            key={item.page}
            onClick={() => onPageChange(item.page)}
            className={`flex flex-col items-center justify-center py-2 px-1 text-xs transition-all duration-200 ${
              currentPage === item.page
                ? 'text-farmer-primary bg-green-50 -translate-y-1 shadow-md'
                : 'text-gray-600 hover:text-farmer-primary hover:bg-gray-50'
            }`}
          >
            <span className="text-lg mb-1">{item.icon}</span>
            <span className="font-medium leading-tight text-center">
              {t(item.labelKey)}
            </span>
          </button>
        ))}
      </div>
    </nav>
  );
};
