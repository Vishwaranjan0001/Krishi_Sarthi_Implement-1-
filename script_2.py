# Create data file with demo data
data_content = '''import { User, FarmData, Translations } from '../types';

export const demoUsers: User[] = [
  {
    username: "farmer",
    password: "123456",
    name_hi: "राज किसान",
    name_en: "Raj Farmer",
    farm_name_hi: "सुनहरा खेत",
    farm_name_en: "Golden Farm"
  },
  {
    username: "किसान",
    password: "farm2024",
    name_hi: "प्रिया शर्मा",
    name_en: "Priya Sharma",
    farm_name_hi: "हरित कृषि",
    farm_name_en: "Green Agriculture"
  }
];

export const farmData: FarmData = {
  dashboard_data: {
    weather: {
      temperature: 28,
      condition: "partly_cloudy",
      icon: "⛅",
      alert_hi: "हल्की बारिश हो सकती है - सिंचाई रोकें",
      alert_en: "Light rain possible - Skip irrigation",
      humidity: 75,
      rainfall: 5,
      wind_speed: 12
    },
    crops: [
      {
        id: "wheat1",
        name_hi: "गेहूं",
        name_en: "Wheat",
        field_hi: "खेत A",
        field_en: "Field A",
        health: "good",
        progress: 85,
        icon: "🌾",
        area: "2.5",
        variety: "HD-2967",
        days_to_harvest: 45,
        expected_yield: 35,
        expected_revenue: 240625
      },
      {
        id: "rice1",
        name_hi: "धान",
        name_en: "Rice",
        field_hi: "खेत B",
        field_en: "Field B",
        health: "excellent",
        progress: 75,
        icon: "🌾",
        area: "3.0",
        variety: "Basmati-1121",
        days_to_harvest: 35,
        expected_yield: 25,
        expected_revenue: 185000
      },
      {
        id: "corn1",
        name_hi: "मक्का",
        name_en: "Corn",
        field_hi: "खेत C",
        field_en: "Field C",
        health: "good",
        progress: 65,
        icon: "🌽",
        area: "1.8",
        variety: "Pioneer-30V92",
        days_to_harvest: 25,
        expected_yield: 22,
        expected_revenue: 156000
      }
    ],
    tasks: [
      {
        id: "task1",
        time: "06:00",
        title_hi: "सुबह की सिंचाई",
        title_en: "Morning Irrigation",
        crop_hi: "गेहूं",
        crop_en: "Wheat",
        field_hi: "खेत A",
        field_en: "Field A",
        icon: "💧",
        priority: "high",
        duration: 2,
        status: "pending"
      },
      {
        time: "10:00",
        title_hi: "कीड़ों की जांच",
        title_en: "Pest Check",
        icon: "🐛",
        priority: "medium",
        field_hi: "खेत B",
        field_en: "Field B",
        estimated_time: "1 hour"
      },
      {
        time: "15:00",
        title_hi: "दवा छिड़काव",
        title_en: "Medicine Spray",
        crop_hi: "धान",
        crop_en: "Rice",
        field_hi: "खेत B",
        field_en: "Field B",
        icon: "🧪",
        priority: "high",
        duration: 2,
        status: "pending"
      }
    ],
    market: [
      {
        crop_hi: "गेहूं",
        crop_en: "Wheat",
        price: 2628,
        change: 4.5,
        trend: "up",
        msp: 2300,
        best_market: "Suratgarh",
        transport_cost: 120
      },
      {
        crop_hi: "धान",
        crop_en: "Rice",
        price: 4650,
        change: 2.1,
        trend: "up",
        msp: 4200,
        best_market: "Ganganagar",
        transport_cost: 180
      }
    ]
  },
  yield_prediction: {
    parameters: [
      { name_hi: "तापमान", name_en: "Temperature", value: "28°C", status: "optimal" },
      { name_hi: "आर्द्रता", name_en: "Humidity", value: "75%", status: "good" },
      { name_hi: "मिट्टी का pH", name_en: "Soil pH", value: "7.2", status: "optimal" },
      { name_hi: "नाइट्रोजन", name_en: "Nitrogen", value: "180ppm", status: "good" },
      { name_hi: "फास्फोरस", name_en: "Phosphorus", value: "35ppm", status: "optimal" },
      { name_hi: "पोटाश", name_en: "Potassium", value: "250ppm", status: "optimal" },
      { name_hi: "बारिश", name_en: "Rainfall", value: "450mm", status: "good" },
      { name_hi: "धूप के घंटे", name_en: "Sunshine Hours", value: "8hrs", status: "optimal" },
      { name_hi: "हवा की गति", name_en: "Wind Speed", value: "12km/h", status: "good" },
      { name_hi: "मिट्टी की नमी", name_en: "Soil Moisture", value: "70%", status: "optimal" }
    ],
    predictions: {
      wheat: { yield: "38 क्विंटल/हेक्टेयर", confidence: "87%" },
      rice: { yield: "45 क्विंटल/हेक्टेयर", confidence: "92%" }
    }
  },
  government_schemes: [
    {
      id: "pmkisan",
      name_hi: "प्रधानमंत्री किसान सम्मान निधि",
      name_en: "PM-KISAN",
      benefit_hi: "₹6,000 सालाना",
      benefit_en: "₹6,000 yearly",
      status: "eligible",
      status_hi: "योग्य हैं",
      status_en: "Eligible",
      icon: "💰"
    },
    {
      id: "pmfby",
      name_hi: "फसल बीमा योजना",
      name_en: "Crop Insurance",
      benefit_hi: "फसल सुरक्षा",
      benefit_en: "Crop Protection",
      status: "enrolled",
      status_hi: "नामांकित",
      status_en: "Enrolled",
      icon: "🛡️"
    },
    {
      name_hi: "किसान क्रेडिट कार्ड",
      name_en: "Kisan Credit Card",
      benefit_hi: "₹3 लाख सीमा",
      benefit_en: "₹3 lakh limit",
      status: "approved",
      status_hi: "स्वीकृत",
      status_en: "Approved",
      icon: "💳"
    }
  ],
  contacts: [
    {
      name_hi: "डॉ. राजेश शर्मा",
      name_en: "Dr. Rajesh Sharma",
      role_hi: "कृषि विशेषज्ञ",
      role_en: "Agricultural Expert",
      phone: "+91-98765-43210",
      department_hi: "कृषि विभाग",
      department_en: "Agriculture Department"
    },
    {
      name_hi: "श्रीमती सुनीता गुप्ता",
      name_en: "Mrs. Sunita Gupta",
      role_hi: "बैंक मैनेजर",
      role_en: "Bank Manager",
      phone: "+91-98765-43211",
      department_hi: "किसान क्रेडिट",
      department_en: "Farmer Credit"
    },
    {
      name_hi: "राहुल सिंह",
      name_en: "Rahul Singh",
      role_hi: "मौसम विशेषज्ञ",
      role_en: "Weather Expert",
      phone: "+91-98765-43212",
      department_hi: "मौसम विभाग",
      department_en: "Meteorological Dept"
    }
  ],
  ai_advice: {
    irrigation_recommendations: [
      {
        priority: "high",
        action_hi: "आज शाम 4 बजे खेत A में 2 घंटे पानी दें",
        action_en: "Water Field A for 2 hours at 4 PM today",
        reason_hi: "मिट्टी में नमी 45% है, गेहूं को 65% चाहिए",
        reason_en: "Soil moisture is 45%, wheat needs 65%",
        confidence: 92,
        field: "Field A",
        crop: "Wheat",
        cost_impact: "₹150 cost, ₹2000 loss prevention",
        icon: "💧"
      }
    ],
    pest_alerts: [
      {
        priority: "critical",
        pest_hi: "माहू (एफिड)",
        pest_en: "Aphids",
        action_hi: "तुरंत नीम का तेल स्प्रे करें",
        action_en: "Spray neem oil immediately",
        reason_hi: "पत्तियों पर छोटे हरे कीड़े दिखे हैं",
        reason_en: "Small green insects spotted on leaves",
        confidence: 94,
        field: "Field A",
        crop: "Wheat",
        organic_solution: "नीम का तेल + साबुन का पानी (₹200, 85% प्रभावी)",
        chemical_solution: "इमिडाक्लोप्रिड स्प्रे (₹450, 95% प्रभावी)",
        icon: "🐛"
      }
    ]
  }
};

export const translations: { hi: Translations; en: Translations } = {
  hi: {
    // Login page
    login_title: "किसान सहायक",
    login_subtitle: "आपका स्मार्ट कृषि सहायक - सफल खेती के लिए",
    username: "उपयोगकर्ता नाम",
    password: "पासवर्ड",
    login_button: "लॉगिन करें",
    demo_credentials: "डेमो लॉगिन विवरण",
    invalid_credentials: "गलत उपयोगकर्ता नाम या पासवर्ड",
    // Navigation
    dashboard: "डैशबोर्ड",
    weather: "मौसम",
    crops: "फसलें",
    tasks: "कार्य",
    market: "बाजार",
    schemes: "योजनाएं",
    contacts: "संपर्क",
    ai_advice: "AI सलाह",
    settings: "सेटिंग्स",
    logout: "लॉगआउट",
    // Dashboard
    good_morning: "सुप्रभात",
    welcome_back: "वापस स्वागत है",
    today_tasks: "आज के कार्य",
    crop_health: "फसल स्वास्थ्य",
    market_prices: "बाजार भाव",
    government_schemes: "सरकारी योजनाएं",
    contact_officials: "अधिकारियों से संपर्क",
    ai_prediction: "AI भविष्यवाणी",
    yield_forecast: "उत्पादन पूर्वानुमान",
    // Weather
    current_temp: "वर्तमान तापमान",
    humidity: "आर्द्रता",
    rainfall: "बारिश",
    wind_speed: "हवा की गति",
    irrigation_alert: "सिंचाई चेतावनी",
    // Crop status
    excellent: "उत्कृष्ट",
    good: "अच्छा",
    needs_attention: "ध्यान चाहिए",
    critical: "गंभीर",
    // Priority
    high_priority: "उच्च प्राथमिकता",
    medium_priority: "मध्यम प्राथमिकता",
    low_priority: "कम प्राथमिकता",
    // Actions
    call_now: "अभी कॉल करें",
    view_details: "विवरण देखें",
    mark_complete: "पूर्ण करें",
    add_task: "नया कार्य जोड़ें",
    // Crop details
    area: "क्षेत्रफल",
    variety: "किस्म",
    growth_progress: "वृद्धि प्रगति",
    days_to_harvest: "कटाई में दिन",
    expected_yield: "अपेक्षित उत्पादन",
    // Market
    msp: "न्यूनतम समर्थन मूल्य",
    market_rate: "बाजार भाव",
    best_market: "बेहतरीन मंडी",
    transport_cost: "परिवहन लागत",
    profit_estimate: "लाभ का अनुमान",
    // AI Advice
    ai_recommendations: "AI सिफारिशें",
    irrigation_advice: "सिंचाई सलाह",
    pest_alerts: "कीट चेतावनी",
    confidence: "विश्वसनीयता"
  },
  en: {
    // Login page
    login_title: "Farm Assistant",
    login_subtitle: "Your Smart Agricultural Assistant - For Successful Farming",
    username: "Username",
    password: "Password",
    login_button: "Login",
    demo_credentials: "Demo Login Details",
    invalid_credentials: "Invalid username or password",
    // Navigation
    dashboard: "Dashboard",
    weather: "Weather",
    crops: "Crops",
    tasks: "Tasks",
    market: "Market",
    schemes: "Schemes",
    contacts: "Contacts",
    ai_advice: "AI Advice",
    settings: "Settings",
    logout: "Logout",
    // Dashboard
    good_morning: "Good Morning",
    welcome_back: "Welcome Back",
    today_tasks: "Today's Tasks",
    crop_health: "Crop Health",
    market_prices: "Market Prices",
    government_schemes: "Government Schemes",
    contact_officials: "Contact Officials",
    ai_prediction: "AI Prediction",
    yield_forecast: "Yield Forecast",
    // Weather
    current_temp: "Current Temperature",
    humidity: "Humidity",
    rainfall: "Rainfall",
    wind_speed: "Wind Speed",
    irrigation_alert: "Irrigation Alert",
    // Crop status
    excellent: "Excellent",
    good: "Good",
    needs_attention: "Needs Attention",
    critical: "Critical",
    // Priority
    high_priority: "High Priority",
    medium_priority: "Medium Priority",
    low_priority: "Low Priority",
    // Actions
    call_now: "Call Now",
    view_details: "View Details",
    mark_complete: "Mark Complete",
    add_task: "Add New Task",
    // Crop details
    area: "Area",
    variety: "Variety",
    growth_progress: "Growth Progress",
    days_to_harvest: "Days to Harvest",
    expected_yield: "Expected Yield",
    // Market
    msp: "MSP",
    market_rate: "Market Rate",
    best_market: "Best Market",
    transport_cost: "Transport Cost",
    profit_estimate: "Profit Estimate",
    // AI Advice
    ai_recommendations: "AI Recommendations",
    irrigation_advice: "Irrigation Advice",
    pest_alerts: "Pest Alerts",
    confidence: "Confidence"
  }
};
'''

with open('src/data/index.ts', 'w') as f:
    f.write(data_content)

print("✅ Data file created: src/data/index.ts")