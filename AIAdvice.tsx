import React from 'react';
import { Card, CardBody, Badge } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';
import { getPriorityColor } from '../../utils';

export const AIAdvice: React.FC = () => {
  const { language, t } = useLanguage();
  const { ai_advice } = farmData;

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">🤖</span>
          {t('ai_advice')}
        </h1>
      </div>

      {/* AI Status */}
      <Card className="bg-gradient-to-r from-purple-50 to-pink-50 border-purple-200">
        <CardBody className="text-center">
          <div className="text-4xl mb-2">🧠</div>
          <div className="text-lg font-semibold text-purple-800 mb-1">
            AI सिस्टम सक्रिय
          </div>
          <div className="text-sm text-purple-600">
            आपकी फसलों का वास्तविक समय में विश्लेषण कर रहा है
          </div>
        </CardBody>
      </Card>

      {/* Pest Alerts */}
      <div>
        <h2 className="text-lg font-semibold text-red-800 mb-4 flex items-center">
          <span className="mr-2">🐛</span>
          कीट चेतावनी
        </h2>
        <div className="space-y-3">
          {ai_advice.pest_alerts.map((alert, index) => (
            <Card key={index} className="border-red-200 bg-red-50">
              <CardBody>
                <div className="flex items-start space-x-3">
                  <div className="text-3xl">{alert.icon}</div>
                  <div className="flex-1">
                    <div className="flex items-start justify-between mb-2">
                      <div>
                        <h3 className="font-semibold text-red-800">
                          {language === 'hi' ? alert.pest_hi : alert.pest_en}
                        </h3>
                        <p className="text-red-700 text-sm mt-1">
                          {alert.field} - {alert.crop}
                        </p>
                      </div>
                      <Badge className="bg-red-200 text-red-800">
                        {alert.confidence}% विश्वसनीय
                      </Badge>
                    </div>

                    <div className="bg-white/70 p-3 rounded-lg mb-3">
                      <div className="font-medium text-red-800 mb-1">तत्काल कार्रवाई:</div>
                      <div className="text-sm text-red-700">
                        {language === 'hi' ? alert.action_hi : alert.action_en}
                      </div>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mb-4">
                      <div className="bg-green-50 border border-green-200 p-3 rounded-lg">
                        <div className="font-medium text-green-800 mb-1">जैविक समाधान:</div>
                        <div className="text-sm text-green-700">{alert.organic_solution}</div>
                      </div>
                      <div className="bg-blue-50 border border-blue-200 p-3 rounded-lg">
                        <div className="font-medium text-blue-800 mb-1">रासायनिक समाधान:</div>
                        <div className="text-sm text-blue-700">{alert.chemical_solution}</div>
                      </div>
                    </div>

                    <div className="flex space-x-2">
                      <button className="bg-red-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-red-700 transition-colors">
                        तुरंत कार्रवाई करें
                      </button>
                      <button className="bg-gray-100 text-gray-700 px-4 py-2 rounded-lg text-sm font-medium hover:bg-gray-200 transition-colors">
                        विस्तृत गाइड
                      </button>
                    </div>
                  </div>
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>

      {/* Irrigation Recommendations */}
      <div>
        <h2 className="text-lg font-semibold text-blue-800 mb-4 flex items-center">
          <span className="mr-2">💧</span>
          सिंचाई सुझाव
        </h2>
        <div className="space-y-3">
          {ai_advice.irrigation_recommendations.map((rec, index) => (
            <Card key={index} className="border-blue-200 bg-blue-50">
              <CardBody>
                <div className="flex items-start space-x-3">
                  <div className="text-3xl">{rec.icon}</div>
                  <div className="flex-1">
                    <div className="flex items-start justify-between mb-2">
                      <div>
                        <h3 className="font-semibold text-blue-800">सिंचाई की सलाह</h3>
                        <p className="text-blue-700 text-sm mt-1">
                          {rec.field} - {rec.crop}
                        </p>
                      </div>
                      <Badge className={getPriorityColor(rec.priority)}>
                        {t(`${rec.priority}_priority`)}
                      </Badge>
                    </div>

                    <div className="bg-white/70 p-3 rounded-lg mb-3">
                      <div className="font-medium text-blue-800 mb-1">सुझाव:</div>
                      <div className="text-sm text-blue-700">
                        {language === 'hi' ? rec.action_hi : rec.action_en}
                      </div>
                    </div>

                    <div className="bg-gray-50 p-3 rounded-lg mb-3">
                      <div className="font-medium text-gray-800 mb-1">कारण:</div>
                      <div className="text-sm text-gray-700">
                        {language === 'hi' ? rec.reason_hi : rec.reason_en}
                      </div>
                    </div>

                    {rec.cost_impact && (
                      <div className="bg-green-50 p-3 rounded-lg mb-3">
                        <div className="font-medium text-green-800 mb-1">आर्थिक प्रभाव:</div>
                        <div className="text-sm text-green-700">{rec.cost_impact}</div>
                      </div>
                    )}

                    <div className="flex justify-between items-center">
                      <div className="text-sm text-blue-600">
                        विश्वसनीयता: {rec.confidence}%
                      </div>
                      <button className="bg-blue-600 text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-blue-700 transition-colors">
                        रिमाइंडर सेट करें
                      </button>
                    </div>
                  </div>
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>

      {/* AI Insights */}
      <Card className="bg-gray-50 border-gray-200">
        <CardBody>
          <h3 className="text-lg font-semibold text-gray-800 mb-3 flex items-center">
            <span className="mr-2">📊</span>
            AI इनसाइट्स
          </h3>
          <div className="space-y-3 text-sm">
            <div className="flex items-start space-x-2">
              <div className="w-2 h-2 bg-green-500 rounded-full mt-2"></div>
              <div>
                <div className="font-medium text-gray-800">मिट्टी की स्थिति उत्कृष्ट</div>
                <div className="text-gray-600">pH स्तर और पोषक तत्व संतुलित हैं</div>
              </div>
            </div>
            <div className="flex items-start space-x-2">
              <div className="w-2 h-2 bg-yellow-500 rounded-full mt-2"></div>
              <div>
                <div className="font-medium text-gray-800">मौसम पैटर्न बदलाव</div>
                <div className="text-gray-600">अगले 5 दिनों में बारिश की संभावना</div>
              </div>
            </div>
            <div className="flex items-start space-x-2">
              <div className="w-2 h-2 bg-blue-500 rounded-full mt-2"></div>
              <div>
                <div className="font-medium text-gray-800">बाजार ट्रेंड सकारात्मक</div>
                <div className="text-gray-600">गेहूं और धान की कीमतें बढ़ रही हैं</div>
              </div>
            </div>
          </div>
        </CardBody>
      </Card>
    </div>
  );
};
