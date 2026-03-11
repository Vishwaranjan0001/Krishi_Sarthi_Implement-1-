import React from 'react';
import { Button } from '../ui';
import { useLanguage } from '../../hooks';
import { User, PageType } from '../../types';

interface HeaderProps {
  user: User | null;
  onLogout: () => void;
}

export const Header: React.FC<HeaderProps> = ({ user, onLogout }) => {
  const { language, toggleLanguage, t } = useLanguage();

  return (
    <header className="bg-gradient-to-r from-farmer-primary to-farmer-success shadow-card sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <div className="flex items-center space-x-3">
            <div className="text-3xl animate-pulse-slow">🌾</div>
            <div className="text-white">
              <h1 className="text-xl font-bold">{t('login_title')}</h1>
              {user && (
                <p className="text-green-100 text-sm">
                  {language === 'hi' ? user.name_hi : user.name_en} -{' '}
                  {language === 'hi' ? user.farm_name_hi : user.farm_name_en}
                </p>
              )}
            </div>
          </div>

          {/* Controls */}
          <div className="flex items-center space-x-4">
            {/* Language Toggle */}
            <Button
              variant="ghost"
              size="sm"
              onClick={toggleLanguage}
              className="text-white hover:bg-white/20 border border-white/30"
            >
              {language === 'hi' ? 'EN' : 'हि'}
            </Button>

            {/* Logout */}
            <Button
              variant="ghost"
              size="sm"
              onClick={onLogout}
              className="text-white hover:bg-red-500/20 border border-white/30 hover:border-red-300"
            >
              {t('logout')}
            </Button>
          </div>
        </div>
      </div>
    </header>
  );
};
