import React from 'react';
import { useAuth, useLanguage, useNavigation } from './hooks';
import { 
  LoginPage, 
  Dashboard, 
  Weather, 
  Crops, 
  Tasks, 
  Market, 
  Schemes, 
  Contacts, 
  AIAdvice,
  Header,
  BottomNav
} from './components';
import { PageType } from './types';

const App: React.FC = () => {
  const { isLoggedIn, currentUser, handleLogin, handleLogout } = useAuth();
  const { currentPage, setCurrentPage } = useNavigation();

  if (!isLoggedIn) {
    return <LoginPage onLogin={handleLogin} />;
  }

  const renderPage = () => {
    switch (currentPage) {
      case 'dashboard':
        return <Dashboard />;
      case 'weather':
        return <Weather />;
      case 'crops':
        return <Crops />;
      case 'tasks':
        return <Tasks />;
      case 'market':
        return <Market />;
      case 'schemes':
        return <Schemes />;
      case 'contacts':
        return <Contacts />;
      case 'ai_advice':
        return <AIAdvice />;
      default:
        return <Dashboard />;
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-emerald-100">
      <Header user={currentUser} onLogout={handleLogout} />

      <main className="container mx-auto px-4 py-6 pb-24">
        {renderPage()}
      </main>

      <BottomNav 
        currentPage={currentPage} 
        onPageChange={setCurrentPage as (page: PageType) => void} 
      />
    </div>
  );
};

export default App;
