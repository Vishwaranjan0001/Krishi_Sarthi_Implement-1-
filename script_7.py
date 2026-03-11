# Create remaining page components - Tasks, Market, Schemes
tasks_component = '''import React from 'react';
import { Card, CardBody, Badge } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';
import { getPriorityColor } from '../../utils';

export const Tasks: React.FC = () => {
  const { language, t } = useLanguage();
  const { tasks } = farmData.dashboard_data;

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">📋</span>
          {t('tasks')}
        </h1>
      </div>

      {/* Today's Tasks */}
      <div>
        <h2 className="text-lg font-semibold text-gray-800 mb-4">
          आज के कार्य ({tasks.length})
        </h2>
        <div className="space-y-3">
          {tasks.map((task, index) => (
            <Card key={index} className="hover:shadow-md transition-shadow">
              <CardBody>
                <div className="flex items-start space-x-4">
                  <div className="text-3xl">{task.icon}</div>
                  <div className="flex-1">
                    <div className="flex items-start justify-between mb-2">
                      <div>
                        <h3 className="font-semibold text-gray-800">
                          {language === 'hi' ? task.title_hi : task.title_en}
                        </h3>
                        <p className="text-gray-600 text-sm mt-1">
                          🕐 {task.time} • {language === 'hi' ? task.field_hi : task.field_en}
                          {task.crop_hi && (
                            <> • {language === 'hi' ? task.crop_hi : task.crop_en}</>
                          )}
                        </p>
                      </div>
                      <Badge className={getPriorityColor(task.priority)}>
                        {t(`${task.priority}_priority`)}
                      </Badge>
                    </div>
                    
                    {task.estimated_time && (
                      <p className="text-sm text-gray-500 mb-3">
                        अनुमानित समय: {task.estimated_time}
                      </p>
                    )}

                    <div className="flex space-x-2">
                      <button className="bg-farmer-primary text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-farmer-primary/90 transition-colors">
                        पूर्ण करें
                      </button>
                      <button className="bg-gray-100 text-gray-700 px-4 py-2 rounded-lg text-sm font-medium hover:bg-gray-200 transition-colors">
                        विवरण
                      </button>
                    </div>
                  </div>
                </div>
              </CardBody>
            </Card>
          ))}
        </div>
      </div>

      {/* Add Task Button */}
      <Card className="border-dashed border-2 border-gray-300 hover:border-farmer-primary transition-colors cursor-pointer">
        <CardBody className="text-center py-8">
          <div className="text-4xl text-gray-400 mb-2">➕</div>
          <div className="text-gray-600 font-medium">नया कार्य जोड़ें</div>
        </CardBody>
      </Card>
    </div>
  );
};
'''

market_component = '''import React from 'react';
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
'''

schemes_component = '''import React from 'react';
import { Card, CardBody, Badge } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';

export const Schemes: React.FC = () => {
  const { language, t } = useLanguage();
  const { government_schemes } = farmData;

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'eligible':
        return 'bg-green-100 text-green-800';
      case 'enrolled':
        return 'bg-blue-100 text-blue-800';
      case 'approved':
        return 'bg-purple-100 text-purple-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">🏛️</span>
          {t('schemes')}
        </h1>
      </div>

      {/* Schemes Overview */}
      <div className="grid grid-cols-3 gap-3">
        <Card className="bg-green-50 border-green-200">
          <CardBody className="text-center py-4">
            <div className="text-xl font-bold text-green-600">
              {government_schemes.filter(s => s.status === 'eligible').length}
            </div>
            <div className="text-green-700 font-medium text-xs">योग्य</div>
          </CardBody>
        </Card>
        <Card className="bg-blue-50 border-blue-200">
          <CardBody className="text-center py-4">
            <div className="text-xl font-bold text-blue-600">
              {government_schemes.filter(s => s.status === 'enrolled').length}
            </div>
            <div className="text-blue-700 font-medium text-xs">नामांकित</div>
          </CardBody>
        </Card>
        <Card className="bg-purple-50 border-purple-200">
          <CardBody className="text-center py-4">
            <div className="text-xl font-bold text-purple-600">
              {government_schemes.filter(s => s.status === 'approved').length}
            </div>
            <div className="text-purple-700 font-medium text-xs">स्वीकृत</div>
          </CardBody>
        </Card>
      </div>

      {/* Schemes List */}
      <div className="space-y-4">
        {government_schemes.map((scheme, index) => (
          <Card key={index} className="hover:shadow-lg transition-shadow bg-gradient-to-r from-orange-50 to-yellow-50 border-orange-200">
            <CardBody>
              <div className="flex items-start space-x-4">
                <div className="text-4xl">{scheme.icon}</div>
                <div className="flex-1">
                  <div className="flex items-start justify-between mb-3">
                    <div>
                      <h3 className="text-lg font-semibold text-gray-800">
                        {language === 'hi' ? scheme.name_hi : scheme.name_en}
                      </h3>
                      <p className="text-gray-600 text-sm mt-1">
                        लाभ: {language === 'hi' ? scheme.benefit_hi : scheme.benefit_en}
                      </p>
                    </div>
                    <Badge className={getStatusColor(scheme.status)}>
                      {language === 'hi' ? scheme.status_hi : scheme.status_en}
                    </Badge>
                  </div>

                  {/* Scheme Details */}
                  <div className="bg-white/70 p-3 rounded-lg mb-4">
                    <div className="text-sm text-gray-700">
                      {scheme.id === 'pmkisan' && (
                        <div>
                          <div className="font-medium mb-2">योजना विवरण:</div>
                          <div>• सालाना ₹6,000 की सहायता</div>
                          <div>• तीन किस्तों में भुगतान</div>
                          <div>• सीधे बैंक खाते में</div>
                        </div>
                      )}
                      {scheme.id === 'pmfby' && (
                        <div>
                          <div className="font-medium mb-2">बीमा कवरेज:</div>
                          <div>• प्राकृतिक आपदा से सुरक्षा</div>
                          <div>• कम प्रीमियम</div>
                          <div>• तुरंत क्लेम सेटलमेंट</div>
                        </div>
                      )}
                      {!scheme.id && (
                        <div>
                          <div className="font-medium mb-2">क्रेडिट सुविधा:</div>
                          <div>• ₹3 लाख तक की सीमा</div>
                          <div>• कम ब्याज दर</div>
                          <div>• आसान EMI</div>
                        </div>
                      )}
                    </div>
                  </div>

                  {/* Action Buttons */}
                  <div className="flex space-x-2">
                    {scheme.status === 'eligible' && (
                      <button className="bg-farmer-primary text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-farmer-primary/90 transition-colors">
                        आवेदन करें
                      </button>
                    )}
                    <button className="bg-gray-100 text-gray-700 px-4 py-2 rounded-lg text-sm font-medium hover:bg-gray-200 transition-colors">
                      विवरण देखें
                    </button>
                  </div>
                </div>
              </div>
            </CardBody>
          </Card>
        ))}
      </div>

      {/* Help Section */}
      <Card className="bg-blue-50 border-blue-200">
        <CardBody>
          <h3 className="text-lg font-semibold text-blue-800 mb-3 flex items-center">
            <span className="mr-2">ℹ️</span>
            सहायता और जानकारी
          </h3>
          <div className="text-sm text-blue-700 space-y-2">
            <div>• योजनाओं के बारे में अधिक जानकारी के लिए संबंधित अधिकारियों से संपर्क करें</div>
            <div>• आवेदन की स्थिति जानने के लिए टोल फ्री नंबर: 1800-180-1551</div>
            <div>• ऑनलाइन आवेदन: pmkisan.gov.in</div>
          </div>
        </CardBody>
      </Card>
    </div>
  );
};
'''

# Create contacts and AI advice components
contacts_component = '''import React from 'react';
import { Card, CardBody } from '../ui';
import { useLanguage } from '../../hooks';
import { farmData } from '../../data';

export const Contacts: React.FC = () => {
  const { language, t } = useLanguage();
  const { contacts } = farmData;

  const handleCall = (phone: string) => {
    window.open(`tel:${phone}`, '_self');
  };

  return (
    <div className="space-y-6">
      <div className="text-center py-4">
        <h1 className="text-2xl font-bold text-gray-800 flex items-center justify-center">
          <span className="mr-2">📞</span>
          {t('contacts')}
        </h1>
      </div>

      {/* Emergency Contacts */}
      <Card className="bg-red-50 border-red-200">
        <CardBody>
          <h3 className="text-lg font-semibold text-red-800 mb-3 flex items-center">
            <span className="mr-2">🚨</span>
            आपातकालीन संपर्क
          </h3>
          <div className="space-y-2">
            <div className="flex justify-between items-center">
              <span className="text-red-700">कृषि हेल्पलाइन</span>
              <button 
                onClick={() => handleCall('1800-180-1551')}
                className="bg-red-600 text-white px-3 py-1 rounded-lg text-sm hover:bg-red-700 transition-colors"
              >
                1800-180-1551
              </button>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-red-700">मौसम चेतावनी</span>
              <button 
                onClick={() => handleCall('1800-180-1962')}
                className="bg-red-600 text-white px-3 py-1 rounded-lg text-sm hover:bg-red-700 transition-colors"
              >
                1800-180-1962
              </button>
            </div>
          </div>
        </CardBody>
      </Card>

      {/* Contacts List */}
      <div className="space-y-4">
        {contacts.map((contact, index) => (
          <Card key={index} className="hover:shadow-lg transition-shadow bg-gradient-to-r from-indigo-50 to-blue-50 border-indigo-200">
            <CardBody>
              <div className="flex items-center space-x-4">
                <div className="w-16 h-16 bg-indigo-100 rounded-full flex items-center justify-center text-2xl">
                  👨‍💼
                </div>
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-gray-800">
                    {language === 'hi' ? contact.name_hi : contact.name_en}
                  </h3>
                  <p className="text-indigo-700 font-medium">
                    {language === 'hi' ? contact.role_hi : contact.role_en}
                  </p>
                  <p className="text-gray-600 text-sm">
                    {language === 'hi' ? contact.department_hi : contact.department_en}
                  </p>
                  <div className="mt-3 flex space-x-2">
                    <button
                      onClick={() => handleCall(contact.phone)}
                      className="bg-farmer-primary text-white px-4 py-2 rounded-lg text-sm font-medium hover:bg-farmer-primary/90 transition-colors flex items-center"
                    >
                      <span className="mr-1">📞</span>
                      {t('call_now')}
                    </button>
                    <button className="bg-gray-100 text-gray-700 px-4 py-2 rounded-lg text-sm font-medium hover:bg-gray-200 transition-colors">
                      मैसेज
                    </button>
                  </div>
                </div>
                <div className="text-right">
                  <div className="text-sm text-gray-600 mb-1">फोन</div>
                  <div className="font-mono text-indigo-600 font-medium">
                    {contact.phone}
                  </div>
                </div>
              </div>
            </CardBody>
          </Card>
        ))}
      </div>

      {/* Quick Links */}
      <Card className="bg-gray-50 border-gray-200">
        <CardBody>
          <h3 className="text-lg font-semibold text-gray-800 mb-3 flex items-center">
            <span className="mr-2">🔗</span>
            उपयोगी लिंक
          </h3>
          <div className="grid grid-cols-2 gap-3">
            <button className="bg-white border border-gray-300 p-3 rounded-lg text-left hover:bg-gray-50 transition-colors">
              <div className="font-medium text-gray-800">मौसम विभाग</div>
              <div className="text-sm text-gray-600">imd.gov.in</div>
            </button>
            <button className="bg-white border border-gray-300 p-3 rounded-lg text-left hover:bg-gray-50 transition-colors">
              <div className="font-medium text-gray-800">कृषि मंत्रालय</div>
              <div className="text-sm text-gray-600">agricoop.gov.in</div>
            </button>
            <button className="bg-white border border-gray-300 p-3 rounded-lg text-left hover:bg-gray-50 transition-colors">
              <div className="font-medium text-gray-800">PM-KISAN</div>
              <div className="text-sm text-gray-600">pmkisan.gov.in</div>
            </button>
            <button className="bg-white border border-gray-300 p-3 rounded-lg text-left hover:bg-gray-50 transition-colors">
              <div className="font-medium text-gray-800">बाजार मूल्य</div>
              <div className="text-sm text-gray-600">agmarknet.gov.in</div>
            </button>
          </div>
        </CardBody>
      </Card>
    </div>
  );
};
'''

ai_advice_component = '''import React from 'react';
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
'''

# Write remaining page components
with open('src/components/pages/Tasks.tsx', 'w') as f:
    f.write(tasks_component)

with open('src/components/pages/Market.tsx', 'w') as f:
    f.write(market_component)

with open('src/components/pages/Schemes.tsx', 'w') as f:
    f.write(schemes_component)

with open('src/components/pages/Contacts.tsx', 'w') as f:
    f.write(contacts_component)

with open('src/components/pages/AIAdvice.tsx', 'w') as f:
    f.write(ai_advice_component)

print("✅ Remaining page components created:")
print("  - src/components/pages/Tasks.tsx")
print("  - src/components/pages/Market.tsx")
print("  - src/components/pages/Schemes.tsx")
print("  - src/components/pages/Contacts.tsx")
print("  - src/components/pages/AIAdvice.tsx")