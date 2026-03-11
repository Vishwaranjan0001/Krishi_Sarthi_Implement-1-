# Smart Farm Assistant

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
