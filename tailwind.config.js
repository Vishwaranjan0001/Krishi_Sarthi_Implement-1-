/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        farmer: {
          primary: '#2ECC71',
          secondary: '#E74C3C',
          warning: '#F39C12',
          info: '#3498DB',
          success: '#27AE60',
          'bg-light': '#F8F9FA',
          'text-dark': '#2C3E50',
        },
        cream: {
          50: '#FCFCF9',
          100: '#FFFFFE',
        },
        charcoal: {
          700: '#1F2121',
          800: '#262828',
        },
        slate: {
          900: '#133443',
          500: '#626C71',
        },
        teal: {
          300: '#32B8C6',
          400: '#2DA6B2',
          500: '#21808D',
          600: '#1D7480',
          700: '#1A6873',
          800: '#2996A1',
        }
      },
      fontFamily: {
        'base': ['Inter', 'system-ui', 'sans-serif'],
        'mono': ['Monaco', 'Consolas', 'monospace'],
      },
      boxShadow: {
        'card': '0 4px 20px rgba(0,0,0,0.15)',
      },
      animation: {
        'pulse-slow': 'pulse 2s infinite',
        'shimmer': 'shimmer 2s infinite',
      },
      keyframes: {
        shimmer: {
          '0%': { transform: 'translateX(-100%)' },
          '100%': { transform: 'translateX(100%)' },
        }
      }
    },
  },
  plugins: [],
  darkMode: 'class',
}
