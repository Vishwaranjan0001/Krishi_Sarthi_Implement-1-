import React from 'react';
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
