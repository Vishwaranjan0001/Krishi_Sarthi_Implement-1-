import React from 'react';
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
