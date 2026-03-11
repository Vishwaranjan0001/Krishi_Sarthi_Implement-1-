# Create utilities file
utils_content = '''import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

export function formatCurrency(amount: number): string {
  return new Intl.NumberFormat('en-IN', {
    style: 'currency',
    currency: 'INR',
    maximumFractionDigits: 0,
  }).format(amount);
}

export function formatNumber(num: number): string {
  return new Intl.NumberFormat('en-IN').format(num);
}

export function getHealthColor(health: string): string {
  switch (health) {
    case 'excellent':
      return 'bg-green-100 text-green-800 border-green-200';
    case 'good':
      return 'bg-blue-100 text-blue-800 border-blue-200';
    case 'needs_attention':
      return 'bg-yellow-100 text-yellow-800 border-yellow-200';
    case 'critical':
      return 'bg-red-100 text-red-800 border-red-200';
    default:
      return 'bg-gray-100 text-gray-800 border-gray-200';
  }
}

export function getPriorityColor(priority: string): string {
  switch (priority) {
    case 'high':
      return 'bg-red-100 text-red-800';
    case 'medium':
      return 'bg-yellow-100 text-yellow-800';
    case 'low':
      return 'bg-blue-100 text-blue-800';
    case 'critical':
      return 'bg-red-200 text-red-900';
    default:
      return 'bg-gray-100 text-gray-800';
  }
}

export function getTrendColor(trend: string): string {
  return trend === 'up' ? 'text-green-600' : 'text-red-600';
}

export function getTrendIcon(trend: string): string {
  return trend === 'up' ? '↗️' : '↘️';
}

export function getParameterStatusColor(status: string): string {
  switch (status) {
    case 'optimal':
      return 'text-green-600 bg-green-50';
    case 'good':
      return 'text-blue-600 bg-blue-50';
    case 'needs_attention':
      return 'text-yellow-600 bg-yellow-50';
    default:
      return 'text-gray-600 bg-gray-50';
  }
}
'''

with open('src/utils/index.ts', 'w') as f:
    f.write(utils_content)

# Create hooks for managing app state
hooks_content = '''import { useState, useEffect } from 'react';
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
'''

with open('src/hooks/index.ts', 'w') as f:
    f.write(hooks_content)

print("✅ Utilities and hooks created:")
print("  - src/utils/index.ts")
print("  - src/hooks/index.ts")