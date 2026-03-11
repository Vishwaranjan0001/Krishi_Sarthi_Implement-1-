import { useState, useEffect } from 'react';
import { Language, User, PageType, Translations } from '../types';
import { demoUsers, translations } from '../data';

export function useAuth() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [currentUser, setCurrentUser] = useState<User | null>(null);
  const [loading, setLoading] = useState(false);

  const handleLogin = (username: string, password: string): boolean => {
    setLoading(true);

    const user = demoUsers.find(u => u.username === username && u.password === password);

    if (user) {
      setCurrentUser(user);
      setIsLoggedIn(true);
      setLoading(false);
      return true;
    }

    setLoading(false);
    return false;
  };

  const handleLogout = () => {
    setIsLoggedIn(false);
    setCurrentUser(null);
  };

  return {
    isLoggedIn,
    currentUser,
    loading,
    handleLogin,
    handleLogout
  };
}

export function useLanguage() {
  const [language, setLanguage] = useState<Language>('hi');

  const toggleLanguage = () => {
    setLanguage(prev => prev === 'hi' ? 'en' : 'hi');
  };

  const t = (key: string): string => {
    return translations[language][key] || key;
  };

  return {
    language,
    toggleLanguage,
    t
  };
}

export function useNavigation() {
  const [currentPage, setCurrentPage] = useState<PageType>('dashboard');

  return {
    currentPage,
    setCurrentPage
  };
}

export function useLocalStorage<T>(key: string, initialValue: T) {
  const [storedValue, setStoredValue] = useState<T>(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch (error) {
      console.error(`Error reading localStorage key "${key}":`, error);
      return initialValue;
    }
  });

  const setValue = (value: T | ((val: T) => T)) => {
    try {
      const valueToStore = value instanceof Function ? value(storedValue) : value;
      setStoredValue(valueToStore);
      window.localStorage.setItem(key, JSON.stringify(valueToStore));
    } catch (error) {
      console.error(`Error setting localStorage key "${key}":`, error);
    }
  };

  return [storedValue, setValue] as const;
}
