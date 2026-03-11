import json
import os

# Create the project structure
project_structure = {
    "package.json": {
        "name": "smart-farm-assistant",
        "private": True,
        "version": "0.0.0",
        "type": "module",
        "scripts": {
            "dev": "vite",
            "build": "tsc && vite build",
            "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0",
            "preview": "vite preview"
        },
        "dependencies": {
            "react": "^18.2.0",
            "react-dom": "^18.2.0",
            "lucide-react": "^0.263.1",
            "clsx": "^2.0.0",
            "tailwind-merge": "^1.14.0"
        },
        "devDependencies": {
            "@types/react": "^18.2.15",
            "@types/react-dom": "^18.2.7",
            "@typescript-eslint/eslint-plugin": "^6.0.0",
            "@typescript-eslint/parser": "^6.0.0",
            "@vitejs/plugin-react": "^4.0.3",
            "autoprefixer": "^10.4.14",
            "eslint": "^8.45.0",
            "eslint-plugin-react-hooks": "^4.6.0",
            "eslint-plugin-react-refresh": "^0.4.3",
            "postcss": "^8.4.27",
            "tailwindcss": "^3.3.0",
            "typescript": "^5.0.2",
            "vite": "^4.4.5"
        }
    },
    "vite.config.ts": """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    open: true
  },
  build: {
    outDir: 'dist',
    sourcemap: true
  }
})
""",
    "tsconfig.json": {
        "compilerOptions": {
            "target": "ES2020",
            "useDefineForClassFields": True,
            "lib": ["ES2020", "DOM", "DOM.Iterable"],
            "module": "ESNext",
            "skipLibCheck": True,
            "moduleResolution": "bundler",
            "allowImportingTsExtensions": True,
            "resolveJsonModule": True,
            "isolatedModules": True,
            "noEmit": True,
            "jsx": "react-jsx",
            "strict": True,
            "noUnusedLocals": True,
            "noUnusedParameters": True,
            "noFallthroughCasesInSwitch": True
        },
        "include": ["src"],
        "references": [{"path": "./tsconfig.node.json"}]
    },
    "tsconfig.node.json": {
        "compilerOptions": {
            "composite": True,
            "skipLibCheck": True,
            "module": "ESNext",
            "moduleResolution": "bundler",
            "allowSyntheticDefaultImports": True
        },
        "include": ["vite.config.ts"]
    },
    "tailwind.config.js": """/** @type {import('tailwindcss').Config} */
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
""",
    "postcss.config.js": """export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
""",
    ".eslintrc.cjs": """module.exports = {
  root: true,
  env: { browser: true, es2020: true },
  extends: [
    'eslint:recommended',
    '@typescript-eslint/recommended',
    'eslint-plugin-react-hooks/recommended',
  ],
  ignorePatterns: ['dist', '.eslintrc.cjs'],
  parser: '@typescript-eslint/parser',
  plugins: ['react-refresh'],
  rules: {
    'react-refresh/only-export-components': [
      'warn',
      { allowConstantExport: true },
    ],
  },
}
"""
}

# Write the config files
for filename, content in project_structure.items():
    if isinstance(content, dict):
        with open(filename, 'w') as f:
            json.dump(content, f, indent=2)
    else:
        with open(filename, 'w') as f:
            f.write(content)

print("✅ Project configuration files created:")
for filename in project_structure.keys():
    print(f"  - {filename}")