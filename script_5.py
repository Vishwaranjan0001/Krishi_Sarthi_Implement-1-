# Create Login page component
login_component = '''import React, { useState } from 'react';
import { Button, Input, Card, CardBody } from '../ui';
import { useLanguage } from '../../hooks';
import { demoUsers } from '../../data';

interface LoginPageProps {
  onLogin: (username: string, password: string) => boolean;
}

export const LoginPage: React.FC<LoginPageProps> = ({ onLogin }) => {
  const { language, toggleLanguage, t } = useLanguage();
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    setTimeout(() => {
      const success = onLogin(username, password);
      if (!success) {
        setError(t('invalid_credentials'));
      }
      setLoading(false);
    }, 500);
  };

  const fillDemoCredentials = (user: typeof demoUsers[0]) => {
    setUsername(user.username);
    setPassword(user.password);
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-100 flex items-center justify-center p-4">
      <div className="w-full max-w-md">
        <Card className="border-2 border-farmer-primary shadow-2xl">
          <CardBody className="p-8">
            {/* Header */}
            <div className="text-center mb-8">
              <div className="text-6xl mb-4 animate-pulse-slow">🌾</div>
              <h1 className="text-2xl font-bold text-farmer-primary mb-2">
                {t('login_title')}
              </h1>
              <p className="text-gray-600 text-sm leading-relaxed">
                {t('login_subtitle')}
              </p>
            </div>

            {/* Language Selector */}
            <div className="flex justify-center mb-6">
              <div className="flex bg-gray-100 rounded-full p-1">
                <button
                  onClick={() => language !== 'hi' && toggleLanguage()}
                  className={`px-4 py-2 rounded-full text-sm font-medium transition-all duration-200 ${
                    language === 'hi'
                      ? 'bg-farmer-primary text-white shadow-md'
                      : 'text-gray-600 hover:text-gray-800'
                  }`}
                >
                  हिंदी
                </button>
                <button
                  onClick={() => language !== 'en' && toggleLanguage()}
                  className={`px-4 py-2 rounded-full text-sm font-medium transition-all duration-200 ${
                    language === 'en'
                      ? 'bg-farmer-primary text-white shadow-md'
                      : 'text-gray-600 hover:text-gray-800'
                  }`}
                >
                  English
                </button>
              </div>
            </div>

            {/* Error Message */}
            {error && (
              <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded-lg mb-6 flex items-center animate-bounce">
                <span className="mr-2">⚠️</span>
                {error}
              </div>
            )}

            {/* Login Form */}
            <form onSubmit={handleSubmit} className="space-y-6">
              <Input
                label={t('username')}
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                required
                className="text-lg"
                placeholder={t('username')}
              />

              <Input
                label={t('password')}
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="text-lg"
                placeholder={t('password')}
              />

              <Button
                type="submit"
                className="w-full py-3 text-lg bg-gradient-to-r from-farmer-primary to-farmer-success hover:from-farmer-success hover:to-farmer-primary transform hover:-translate-y-1 shadow-lg hover:shadow-xl transition-all duration-200"
                loading={loading}
              >
                {loading ? (
                  <span className="flex items-center">
                    <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin mr-2" />
                    {language === 'hi' ? 'लॉगिन हो रहा है...' : 'Logging in...'}
                  </span>
                ) : (
                  t('login_button')
                )}
              </Button>
            </form>

            {/* Demo Credentials */}
            <div className="mt-8 p-4 bg-green-50 border border-green-200 rounded-lg">
              <div className="flex items-center mb-3 text-green-700 font-semibold text-sm">
                <span className="mr-2">🔑</span>
                {t('demo_credentials')}
              </div>
              <div className="space-y-2">
                {demoUsers.map((user, index) => (
                  <div key={index} className="flex justify-between items-center text-xs">
                    <div>
                      <span className="font-medium text-green-800">
                        {language === 'hi' ? user.name_hi : user.name_en}
                      </span>
                      <div className="text-green-600">
                        {language === 'hi' ? user.farm_name_hi : user.farm_name_en}
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => fillDemoCredentials(user)}
                      className="bg-green-100 hover:bg-green-200 text-green-800 px-3 py-1 rounded-full text-xs font-medium transition-colors duration-200"
                    >
                      {language === 'hi' ? 'उपयोग करें' : 'Use'}
                    </button>
                  </div>
                ))}
              </div>
            </div>

            <div className="mt-6 text-xs text-gray-500 text-center">
              🔒 {language === 'hi' 
                ? 'आपकी जानकारी पूरी तरह सुरक्षित है।'
                : 'Your information is completely secure.'
              }
            </div>
          </CardBody>
        </Card>
      </div>
    </div>
  );
};
'''

# Create Header component
header_component = '''import React from 'react';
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
'''

# Create Bottom Navigation component
bottom_nav_component = '''import React from 'react';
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
'''

# Write the components
with open('src/components/pages/LoginPage.tsx', 'w') as f:
    f.write(login_component)

with open('src/components/Header.tsx', 'w') as f:
    f.write(header_component)

with open('src/components/BottomNav.tsx', 'w') as f:
    f.write(bottom_nav_component)

print("✅ Layout components created:")
print("  - src/components/pages/LoginPage.tsx")
print("  - src/components/Header.tsx")
print("  - src/components/BottomNav.tsx")