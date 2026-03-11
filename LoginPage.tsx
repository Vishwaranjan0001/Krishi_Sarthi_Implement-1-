import React, { useState } from 'react';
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
