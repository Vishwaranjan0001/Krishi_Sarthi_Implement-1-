import React from 'react';
import { Card, CardBody, Badge } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';
import { getTrendColor, getTrendIcon, formatCurrency } from '../../utils';

export const Market: React.FC = () => {
  const { language, t } = useLanguage();
  const { market } = farmData.dashboard_data;

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">💰</span>
          {t('market')}
        </h1>
      </div>

      {/* Market Overview */}
      <div className="grid grid-cols-2 gap-4">
        <Card className="bg-green-50 border-green-200">
          <CardBody className="text-center">
            <div className="text-2xl font-bold text-green-600">
              {market.filter(item => item.trend === 'up').length}
            </div>
            <div className="text-green-700 font-medium text-sm">बढ़ती कीमतें</div>
          </CardBody>
        </Card>
        <Card className="bg-blue-50 border-blue-200">
          <CardBody className="text-center">
            <div className="text-2xl font-bold text-blue-600">
              ₹{Math.round(market.reduce((avg, item) => avg + item.price, 0) / market.length)}
            </div>
            <div className="text-blue-700 font-medium text-sm">औसत मूल्य</div>
          </CardBody>
        </Card>
      </div>

      {/* Market Prices */}
      <div className="space-y-4">
        {market.map((item, index) => (
          <Card key={index} className="hover:shadow-lg transition-shadow bg-gradient-to-r from-purple-50 to-pink-50 border-purple-200">
            <CardBody>
              <div className="flex justify-between items-start">
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-gray-800 mb-2">
                    {language === 'hi' ? item.crop_hi : item.crop_en}
                  </h3>

                  <div className="space-y-2 text-sm">
                    <div className="flex justify-between">
                      <span className="text-gray-600">बाजार मूल्य:</span>
                      <span className="font-semibold">₹{item.price}/क्विंटल</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">{t('msp')}:</span>
                      <span className="font-semibold">₹{item.msp}/क्विंटल</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">{t('best_market')}:</span>
                      <span className="font-semibold">{item.best_market}</span>
                    </div>
                    <div className="flex justify-between">
                      <span className="text-gray-600">परिवहन:</span>
                      <span className="font-semibold">₹{item.transport_cost}/क्विंटल</span>
                    </div>
                  </div>
                </div>

                <div className="text-right ml-4">
                  <div className="text-2xl font-bold text-purple-600 mb-2">
                    ₹{item.price}
                  </div>
                  <div className={`text-sm font-medium flex items-center ${getTrendColor(item.trend)}`}>
                    {getTrendIcon(item.trend)} {item.change}%
                  </div>
                  <div className="mt-2">
                    {item.price > item.msp ? (
                      <Badge variant="success">MSP से ऊपर</Badge>
                    ) : (
                      <Badge variant="warning">MSP से नीचे</Badge>
                    )}
                  </div>
                </div>
              </div>

              {/* Profit Calculation */}
              <div className="mt-4 p-3 bg-white/70 rounded-lg">
                <div className="text-sm text-gray-700 mb-1">अनुमानित लाभ (प्रति क्विंटल):</div>
                <div className="text-lg font-bold text-green-600">
                  ₹{item.price - item.transport_cost - item.msp}
                </div>
              </div>
            </CardBody>
          </Card>
        ))}
      </div>

      {/* Market Tips */}
      <Card className="bg-yellow-50 border-yellow-200">
        <CardBody>
          <h3 className="text-lg font-semibold text-yellow-800 mb-3 flex items-center">
            <span className="mr-2">💡</span>
            बाजार सुझाव
          </h3>
          <div className="space-y-2 text-sm text-yellow-700">
            <div>• गेहूं की कीमत में 4.5% की वृद्धि हुई है - बेचने का अच्छा समय</div>
            <div>• धान की मांग बढ़ रही है - अगले सप्ताह तक प्रतीक्षा करें</div>
            <div>• सुरतगढ़ मंडी में सबसे अच्छी दरें मिल रही हैं</div>
          </div>
        </CardBody>
      </Card>
    </div>
  );
};
