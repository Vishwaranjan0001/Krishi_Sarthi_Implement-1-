# Create Dashboard component
dashboard_component = '''import React from 'react';
import { Card, CardBody, Badge, Progress } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';
import { formatCurrency, getHealthColor, getPriorityColor, getTrendIcon } from '../../utils';

export const Dashboard: React.FC = () => {
  const { language, t } = useLanguage();
  const { dashboard_data } = farmData;

  return (
    <div className="space-y-6">
      {/* Welcome Section */}
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800">
          {t('good_morning')} 🌅
        </h1>
        <p className="text-gray-600 mt-1">{t('welcome_back')}</p>
      </div>

      {/* Weather Widget */}
      <Card className="bg-gradient-to-br from-blue-400 to-blue-600 text-white border-0 shadow-lg">
        <CardBody>
          <div className="flex items-center justify-between">
            <div>
              <div className="text-4xl font-bold mb-2">
                {dashboard_data.weather.temperature}°C
              </div>
              <div className="text-blue-100">
                {dashboard_data.weather.icon} {t('current_temp')}
              </div>
            </div>
            <div className="text-right text-sm text-blue-100 space-y-1">
              <div>{t('humidity')}: {dashboard_data.weather.humidity}%</div>
              <div>{t('rainfall')}: {dashboard_data.weather.rainfall}mm</div>
              <div>{t('wind_speed')}: {dashboard_data.weather.wind_speed}km/h</div>
            </div>
          </div>
          <div className="mt-4 p-3 bg-white/20 rounded-lg backdrop-blur-sm">
            <div className="text-sm font-medium mb-1">⚠️ {t('irrigation_alert')}</div>
            <div className="text-sm">
              {language === 'hi' 
                ? dashboard_data.weather.alert_hi 
                : dashboard_data.weather.alert_en}
            </div>
          </div>
        </CardBody>
      </Card>

      {/* Quick Stats */}
      <div className="grid grid-cols-2 gap-4">
        <Card className="bg-green-50 border-green-200">
          <CardBody className="text-center">
            <div className="text-2xl font-bold text-green-600">
              {dashboard_data.crops.length}
            </div>
            <div className="text-green-700 text-sm font-medium">
              {t('crops')}
            </div>
          </CardBody>
        </Card>
        
        <Card className="bg-orange-50 border-orange-200">
          <CardBody className="text-center">
            <div className="text-2xl font-bold text-orange-600">
              {dashboard_data.tasks.length}
            </div>
            <div className="text-orange-700 text-sm font-medium">
              {t('today_tasks')}
            </div>
          </CardBody>
        </Card>
      </div>

      {/* Crop Health Overview */}
      <div>
        <h2 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
          🌾 {t('crop_health')}
        </h2>
        <div className="space-y-3">
          {dashboard_data.crops.map((crop) => (
            <Card key={crop.id} className="hover:shadow-md transition-shadow">
              <CardBody className="py-4">
                <div className="flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <div className="text-2xl">{crop.icon}</div>
                    <div>
                      <div className="font-medium text-gray-800">
                        {language === 'hi' ? crop.name_hi : crop.name_en}
                      </div>
                      <div className="text-sm text-gray-500">
                        {language === 'hi' ? crop.field_hi : crop.field_en} • {crop.area} हेक्टेयर
                      </div>
                    </div>
                  </div>
                  <div className="text-right">
                    <Badge className={getHealthColor(crop.health)}>
                      {t(crop.health)}
                    </Badge>
                  </div>
                </div>
                <div className="mt-3">
                  <Progress 
                    value={crop.progress} 
                    color="green" 
                    showLabel 
                    className="mb-2"
                  />
                  <div className="flex justify-between text-sm text-gray-600">
                    <span>{crop.days_to_harvest} दिन बचे</span>
                    <span>{formatCurrency(crop.expected_revenue)}</span>
                  </div>
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>

      {/* Today's Tasks */}
      <div>
        <h2 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
          📋 {t('today_tasks')}
        </h2>
        <div className="space-y-3">
          {dashboard_data.tasks.map((task, index) => (
            <Card key={index} className="hover:shadow-md transition-shadow">
              <CardBody className="py-4">
                <div className="flex items-start space-x-3">
                  <div className="text-2xl">{task.icon}</div>
                  <div className="flex-1">
                    <div className="flex items-start justify-between">
                      <div>
                        <div className="font-medium text-gray-800">
                          {language === 'hi' ? task.title_hi : task.title_en}
                        </div>
                        <div className="text-sm text-gray-500 mt-1">
                          🕐 {task.time} • {language === 'hi' ? task.field_hi : task.field_en}
                        </div>
                      </div>
                      <Badge className={getPriorityColor(task.priority)}>
                        {t(`${task.priority}_priority`)}
                      </Badge>
                    </div>
                  </div>
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>

      {/* Market Prices */}
      <div>
        <h2 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
          💰 {t('market_prices')}
        </h2>
        <div className="space-y-3">
          {dashboard_data.market.map((item, index) => (
            <Card key={index} className="bg-gradient-to-r from-purple-50 to-pink-50 border-purple-200">
              <CardBody className="py-4">
                <div className="flex justify-between items-center">
                  <div>
                    <div className="font-semibold text-gray-800">
                      {language === 'hi' ? item.crop_hi : item.crop_en}
                    </div>
                    <div className="text-sm text-gray-600">
                      {t('best_market')}: {item.best_market}
                    </div>
                  </div>
                  <div className="text-right">
                    <div className="text-xl font-bold text-purple-600">
                      ₹{item.price}
                    </div>
                    <div className={`text-sm flex items-center justify-end ${
                      item.trend === 'up' ? 'text-green-600' : 'text-red-600'
                    }`}>
                      {getTrendIcon(item.trend)} {item.change}%
                    </div>
                  </div>
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>
    </div>
  );
};
'''

# Create Weather component
weather_component = '''import React from 'react';
import { Card, CardHeader, CardBody, Badge } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';

export const Weather: React.FC = () => {
  const { language, t } = useLanguage();
  const { weather } = farmData.dashboard_data;

  const weatherDetails = [
    { label: t('humidity'), value: `${weather.humidity}%`, icon: '💧' },
    { label: t('rainfall'), value: `${weather.rainfall}mm`, icon: '🌧️' },
    { label: t('wind_speed'), value: `${weather.wind_speed}km/h`, icon: '💨' },
  ];

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">🌤️</span>
          {t('weather')}
        </h1>
      </div>

      {/* Current Weather */}
      <Card className="bg-gradient-to-br from-blue-400 via-blue-500 to-blue-600 text-white border-0 shadow-xl">
        <CardBody className="text-center py-8">
          <div className="text-6xl mb-4">{weather.icon}</div>
          <div className="text-5xl font-bold mb-2">{weather.temperature}°C</div>
          <div className="text-blue-100 text-lg mb-6 capitalize">
            {weather.condition.replace('_', ' ')}
          </div>
          
          <div className="grid grid-cols-3 gap-4 text-center">
            {weatherDetails.map((detail, index) => (
              <div key={index} className="bg-white/20 rounded-lg p-3 backdrop-blur-sm">
                <div className="text-2xl mb-1">{detail.icon}</div>
                <div className="text-lg font-semibold">{detail.value}</div>
                <div className="text-sm text-blue-100">{detail.label}</div>
              </div>
            ))}
          </div>
        </CardBody>
      </Card>

      {/* Weather Alert */}
      <Card className="border-orange-200 bg-orange-50">
        <CardHeader>
          <h3 className="text-lg font-semibold text-orange-800 flex items-center">
            <span className="mr-2">⚠️</span>
            {t('irrigation_alert')}
          </h3>
        </CardHeader>
        <CardBody>
          <p className="text-orange-700">
            {language === 'hi' ? weather.alert_hi : weather.alert_en}
          </p>
        </CardBody>
      </Card>

      {/* Weekly Forecast */}
      <div>
        <h2 className="text-lg font-semibold text-gray-800 mb-4 flex items-center">
          📅 साप्ताहिक पूर्वानुमान
        </h2>
        <div className="grid grid-cols-7 gap-2">
          {['सोम', 'मंगल', 'बुध', 'गुरु', 'शुक्र', 'शनि', 'रवि'].map((day, index) => (
            <Card key={index} className="text-center">
              <CardBody className="py-3">
                <div className="text-xs font-medium text-gray-600 mb-2">{day}</div>
                <div className="text-2xl mb-2">
                  {index < 3 ? '⛅' : index < 5 ? '☀️' : '🌧️'}
                </div>
                <div className="text-sm font-semibold text-gray-800">
                  {28 + (index % 3)}°
                </div>
                <div className="text-xs text-gray-500">
                  {22 + (index % 2)}°
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>

      {/* Weather Tips */}
      <Card className="bg-green-50 border-green-200">
        <CardHeader>
          <h3 className="text-lg font-semibold text-green-800 flex items-center">
            <span className="mr-2">💡</span>
            मौसम सुझाव
          </h3>
        </CardHeader>
        <CardBody>
          <div className="space-y-3">
            <div className="flex items-start space-x-3">
              <div className="text-green-600 text-xl">🌾</div>
              <div>
                <div className="font-medium text-green-800">फसल की देखभाल</div>
                <div className="text-sm text-green-700">
                  वर्तमान आर्द्रता {weather.humidity}% है, जो गेहूं के लिए अच्छी है।
                </div>
              </div>
            </div>
            <div className="flex items-start space-x-3">
              <div className="text-blue-600 text-xl">💧</div>
              <div>
                <div className="font-medium text-green-800">सिंचाई सुझाव</div>
                <div className="text-sm text-green-700">
                  आज शाम तक बारिश हो सकती है, सिंचाई स्थगित करें।
                </div>
              </div>
            </div>
          </div>
        </CardBody>
      </Card>
    </div>
  );
};
'''

# Create Crops component
crops_component = '''import React from 'react';
import { Card, CardBody, Badge, Progress } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';
import { formatCurrency, getHealthColor } from '../../utils';

export const Crops: React.FC = () => {
  const { language, t } = useLanguage();
  const { crops } = farmData.dashboard_data;

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">🌾</span>
          {t('crops')}
        </h1>
      </div>

      {/* Crops Overview */}
      <div className="grid grid-cols-2 gap-4">
        <Card className="bg-green-50 border-green-200">
          <CardBody className="text-center">
            <div className="text-3xl font-bold text-green-600">{crops.length}</div>
            <div className="text-green-700 font-medium">कुल फसलें</div>
          </CardBody>
        </Card>
        <Card className="bg-blue-50 border-blue-200">
          <CardBody className="text-center">
            <div className="text-3xl font-bold text-blue-600">
              {crops.reduce((sum, crop) => sum + parseFloat(crop.area), 0).toFixed(1)}
            </div>
            <div className="text-blue-700 font-medium">हेक्टेयर</div>
          </CardBody>
        </Card>
      </div>

      {/* Crops List */}
      <div className="space-y-4">
        {crops.map((crop) => (
          <Card key={crop.id} className="hover:shadow-lg transition-all duration-200">
            <CardBody>
              <div className="flex items-start space-x-4">
                <div className="text-4xl">{crop.icon}</div>
                <div className="flex-1">
                  <div className="flex items-start justify-between mb-3">
                    <div>
                      <h3 className="text-lg font-semibold text-gray-800">
                        {language === 'hi' ? crop.name_hi : crop.name_en}
                      </h3>
                      <p className="text-gray-600 text-sm">
                        {language === 'hi' ? crop.field_hi : crop.field_en} • {crop.variety}
                      </p>
                    </div>
                    <Badge className={getHealthColor(crop.health)}>
                      {t(crop.health)}
                    </Badge>
                  </div>

                  {/* Progress */}
                  <div className="mb-4">
                    <Progress 
                      value={crop.progress} 
                      color="green" 
                      showLabel 
                      className="mb-2"
                    />
                    <div className="flex justify-between text-sm text-gray-600">
                      <span>वृद्धि प्रगति: {crop.progress}%</span>
                      <span>{crop.days_to_harvest} दिन बचे</span>
                    </div>
                  </div>

                  {/* Details Grid */}
                  <div className="grid grid-cols-2 gap-4 text-sm">
                    <div className="bg-gray-50 p-3 rounded-lg">
                      <div className="text-gray-600 mb-1">{t('area')}</div>
                      <div className="font-semibold text-gray-800">{crop.area} हेक्टेयर</div>
                    </div>
                    <div className="bg-gray-50 p-3 rounded-lg">
                      <div className="text-gray-600 mb-1">{t('expected_yield')}</div>
                      <div className="font-semibold text-gray-800">{crop.expected_yield} क्विंटल/हेक्टेयर</div>
                    </div>
                    <div className="bg-green-50 p-3 rounded-lg col-span-2">
                      <div className="text-green-600 mb-1">अपेक्षित आय</div>
                      <div className="font-bold text-green-800 text-lg">
                        {formatCurrency(crop.expected_revenue)}
                      </div>
                    </div>
                  </div>

                  {/* Action Buttons */}
                  <div className="flex space-x-2 mt-4">
                    <button className="flex-1 bg-farmer-primary text-white py-2 px-4 rounded-lg text-sm font-medium hover:bg-farmer-primary/90 transition-colors">
                      विवरण देखें
                    </button>
                    <button className="flex-1 bg-gray-100 text-gray-700 py-2 px-4 rounded-lg text-sm font-medium hover:bg-gray-200 transition-colors">
                      कार्य जोड़ें
                    </button>
                  </div>
                </div>
              </div>
            </CardBody>
          </Card>
        ))}
      </div>
    </div>
  );
};
'''

# Write the page components
with open('src/components/pages/Dashboard.tsx', 'w') as f:
    f.write(dashboard_component)

with open('src/components/pages/Weather.tsx', 'w') as f:
    f.write(weather_component)

with open('src/components/pages/Crops.tsx', 'w') as f:
    f.write(crops_component)

print("✅ Main page components created:")
print("  - src/components/pages/Dashboard.tsx")
print("  - src/components/pages/Weather.tsx")
print("  - src/components/pages/Crops.tsx")