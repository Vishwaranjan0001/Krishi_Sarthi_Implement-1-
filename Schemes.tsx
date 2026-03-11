import React from 'react';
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
