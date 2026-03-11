import React from 'react';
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
