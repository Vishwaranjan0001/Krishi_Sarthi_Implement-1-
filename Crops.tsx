import React from 'react';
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
