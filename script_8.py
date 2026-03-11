# Create index files for components
pages_index = '''export { LoginPage } from './LoginPage';
export { Dashboard } from './Dashboard';
export { Weather } from './Weather';
export { Crops } from './Crops';
export { Tasks } from './Tasks';
export { Market } from './Market';
export { Schemes } from './Schemes';
export { Contacts } from './Contacts';
export { AIAdvice } from './AIAdvice';
'''

components_index = '''export * from './ui';
export { Header } from './Header';
export { BottomNav } from './BottomNav';
export * from './pages';
'''

with open('src/components/pages/index.ts', 'w') as f:
    f.write(pages_index)

with open('src/components/index.ts', 'w') as f:
    f.write(components_index)

# Create the main App component
app_component = '''import React from 'react';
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
'''

# Create main.tsx
main_tsx = '''import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.tsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
'''

# Create index.css with Tailwind imports
index_css = '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * {
    @apply box-border;
  }
  
  html {
    @apply antialiased;
  }
  
  body {
    @apply font-base text-gray-900 leading-normal;
  }
}

@layer components {
  .container {
    @apply w-full mx-auto px-4;
  }
  
  @screen sm {
    .container {
      @apply max-w-screen-sm;
    }
  }
  
  @screen md {
    .container {
      @apply max-w-screen-md;
    }
  }
  
  @screen lg {
    .container {
      @apply max-w-screen-lg;
    }
  }
  
  @screen xl {
    .container {
      @apply max-w-screen-xl;
    }
  }
}

@layer utilities {
  .shimmer {
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    animation: shimmer 2s infinite;
  }
  
  @keyframes shimmer {
    0% {
      transform: translateX(-100%);
    }
    100% {
      transform: translateX(100%);
    }
  }
}

/* Custom scrollbar */
::-webkit-scrollbar {
  width: 6px;
}

::-webkit-scrollbar-track {
  @apply bg-gray-100 rounded-full;
}

::-webkit-scrollbar-thumb {
  @apply bg-gray-300 rounded-full;
}

::-webkit-scrollbar-thumb:hover {
  @apply bg-gray-400;
}

/* Smooth scrolling */
html {
  scroll-behavior: smooth;
}

/* Focus styles */
:focus-visible {
  @apply outline-2 outline-farmer-primary outline-offset-2;
}
'''

# Write the main files
with open('src/App.tsx', 'w') as f:
    f.write(app_component)

with open('src/main.tsx', 'w') as f:
    f.write(main_tsx)

with open('src/index.css', 'w') as f:
    f.write(index_css)

# Create vite-env.d.ts for TypeScript
vite_env = '''/// <reference types="vite/client" />
'''

with open('src/vite-env.d.ts', 'w') as f:
    f.write(vite_env)

# Create a README file with instructions
readme_content = '''# Smart Farm Assistant

A modern React + Vite + TypeScript + Tailwind CSS farming application for smart agriculture management.

## Features

- 🌾 Crop management and monitoring
- 🌤️ Weather forecasting and alerts
- 📋 Task scheduling and management
- 💰 Market price tracking
- 🏛️ Government schemes information
- 📞 Important contacts directory
- 🤖 AI-powered recommendations
- 🌍 Multi-language support (Hindi/English)

## Tech Stack

- **Frontend**: React 18 + TypeScript
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **State Management**: React Hooks

## Getting Started

### Prerequisites

- Node.js 16+ 
- npm or yarn

### Installation

1. Clone the repository
```bash
git clone <repository-url>
cd smart-farm-assistant
```

2. Install dependencies
```bash
npm install
```

3. Start the development server
```bash
npm run dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser

### Demo Login Credentials

**User 1:**
- Username: `farmer`
- Password: `123456`
- Name: राज किसान / Raj Farmer
- Farm: सुनहरा खेत / Golden Farm

**User 2:**
- Username: `किसान`
- Password: `farm2024`
- Name: प्रिया शर्मा / Priya Sharma  
- Farm: हरित कृषि / Green Agriculture

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint

## Project Structure

```
src/
├── components/
│   ├── ui/              # Reusable UI components
│   ├── pages/           # Page components
│   ├── Header.tsx       # App header
│   ├── BottomNav.tsx    # Bottom navigation
│   └── index.ts         # Component exports
├── data/
│   └── index.ts         # Demo data and translations
├── hooks/
│   └── index.ts         # Custom React hooks
├── types/
│   └── index.ts         # TypeScript type definitions
├── utils/
│   └── index.ts         # Utility functions
├── App.tsx              # Main app component
├── main.tsx             # App entry point
└── index.css            # Global styles
```

## Features Overview

### 🏠 Dashboard
- Weather overview with alerts
- Crop health monitoring
- Today's task list
- Market price highlights

### 🌤️ Weather
- Current weather conditions
- 7-day forecast
- Weather-based farming tips
- Irrigation alerts

### 🌾 Crops
- Crop health status
- Growth progress tracking
- Expected yield calculations
- Revenue projections

### 📋 Tasks
- Daily task management
- Priority-based sorting
- Progress tracking
- Smart reminders

### 💰 Market
- Real-time price tracking
- MSP comparisons
- Profit calculations
- Market trends

### 🏛️ Government Schemes
- Scheme eligibility status
- Application tracking
- Benefit calculations
- Contact information

### 📞 Contacts
- Agricultural experts
- Government officials
- Emergency helplines
- Useful websites

### 🤖 AI Advice
- Crop disease detection
- Irrigation recommendations
- Pest control suggestions
- Weather-based insights

## Customization

### Adding New Languages
1. Update `translations` object in `src/data/index.ts`
2. Add language option in language selector
3. Update `Language` type in `src/types/index.ts`

### Adding New Features
1. Create new page component in `src/components/pages/`
2. Add route to navigation in `src/components/BottomNav.tsx`
3. Update `PageType` in `src/types/index.ts`
4. Add page renderer in `src/App.tsx`

### Styling
- Modify Tailwind config in `tailwind.config.js`
- Update color scheme in CSS variables
- Customize components in `src/components/ui/`

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.
'''

with open('README.md', 'w') as f:
    f.write(readme_content)

print("✅ Main application files created:")
print("  - src/components/pages/index.ts")
print("  - src/components/index.ts")
print("  - src/App.tsx")
print("  - src/main.tsx")
print("  - src/index.css")
print("  - src/vite-env.d.ts")
print("  - README.md")

print("\n🎉 Project setup complete!")
print("\nTo get started:")
print("1. npm install")
print("2. npm run dev")
print("3. Open http://localhost:3000")
print("\nDemo credentials:")
print("  Username: farmer | Password: 123456")
print("  Username: किसान | Password: farm2024")