# Create index.html
index_html = '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Smart Farm Assistant</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>'''

# Create src directory structure
import os

# Create directories
directories = [
    'src',
    'src/components',
    'src/components/ui',
    'src/components/pages',
    'src/types',
    'src/data',
    'src/hooks',
    'src/utils',
    'public'
]

for directory in directories:
    os.makedirs(directory, exist_ok=True)

# Write index.html
with open('index.html', 'w') as f:
    f.write(index_html)

# Create types
types_content = '''export interface User {
  username: string;
  password: string;
  name_hi: string;
  name_en: string;
  farm_name_hi: string;
  farm_name_en: string;
}

export interface Weather {
  temperature: number;
  condition: string;
  icon: string;
  alert_hi: string;
  alert_en: string;
  humidity: number;
  rainfall: number;
  wind_speed: number;
}

export interface Crop {
  id: string;
  name_hi: string;
  name_en: string;
  field_hi: string;
  field_en: string;
  health: 'excellent' | 'good' | 'needs_attention' | 'critical';
  progress: number;
  icon: string;
  area: string;
  variety: string;
  days_to_harvest: number;
  expected_yield: number;
  expected_revenue: number;
}

export interface Task {
  id?: string;
  time: string;
  title_hi: string;
  title_en: string;
  crop_hi?: string;
  crop_en?: string;
  field_hi?: string;
  field_en?: string;
  icon: string;
  priority: 'high' | 'medium' | 'low';
  duration?: number;
  status?: 'pending' | 'completed';
  estimated_time?: string;
}

export interface MarketPrice {
  crop_hi: string;
  crop_en: string;
  price: number;
  change: number;
  trend: 'up' | 'down';
  msp: number;
  best_market: string;
  transport_cost: number;
}

export interface YieldParameter {
  name_hi: string;
  name_en: string;
  value: string;
  status: 'optimal' | 'good' | 'needs_attention';
}

export interface YieldPrediction {
  yield: string;
  confidence: string;
}

export interface GovernmentScheme {
  id?: string;
  name_hi: string;
  name_en: string;
  benefit_hi: string;
  benefit_en: string;
  status: 'eligible' | 'enrolled' | 'approved';
  status_hi: string;
  status_en: string;
  icon: string;
}

export interface Contact {
  name_hi: string;
  name_en: string;
  role_hi: string;
  role_en: string;
  phone: string;
  department_hi: string;
  department_en: string;
}

export interface AIRecommendation {
  priority: 'high' | 'medium' | 'low' | 'critical';
  action_hi: string;
  action_en: string;
  reason_hi: string;
  reason_en: string;
  confidence: number;
  field: string;
  crop: string;
  cost_impact?: string;
  icon: string;
}

export interface PestAlert extends AIRecommendation {
  pest_hi: string;
  pest_en: string;
  organic_solution: string;
  chemical_solution: string;
}

export interface FarmData {
  dashboard_data: {
    weather: Weather;
    crops: Crop[];
    tasks: Task[];
    market: MarketPrice[];
  };
  yield_prediction: {
    parameters: YieldParameter[];
    predictions: {
      wheat: YieldPrediction;
      rice: YieldPrediction;
    };
  };
  government_schemes: GovernmentScheme[];
  contacts: Contact[];
  ai_advice: {
    irrigation_recommendations: AIRecommendation[];
    pest_alerts: PestAlert[];
  };
}

export interface Translations {
  [key: string]: string;
}

export type Language = 'hi' | 'en';

export type PageType = 'dashboard' | 'weather' | 'crops' | 'tasks' | 'market' | 'schemes' | 'contacts' | 'ai_advice' | 'settings';
'''

with open('src/types/index.ts', 'w') as f:
    f.write(types_content)

print("✅ Project structure created:")
print("  - index.html")
print("  - src/ directory structure")
print("  - src/types/index.ts")