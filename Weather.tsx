import React from 'react';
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
