#K最近邻算法实战-酒的分类
from sklearn.datasets import load_wine

wine_dataset = load_wine()

#print('\n\n\n')
#print('代码运行结果：')
#print('===============')
#print('红酒数据集中的键：\n{}'.format(wine_dataset.keys()))
#print('====================')
#print('\n\n\n')

#print('\n\n\n')
#print('代码运行情况：')
#print('===============')
#print('数据概况：{}'.format(wine_dataset['dataset'].shape))
#print('====================')
#print('\n\n\n')

#print(wine_dataset['DESCR'])

#导入数据集拆分工具
from sklearn.model_selection import train_test_split
X_train,X_test,y_train,y_test = train_test_split(wine_dataset['dataset'],wine_dataset['target']
                                                 ,random_state=0)

#print('\n\n\n')
#print('代码运行情况：')
#print('===============')
#print('X_train shape：{}'.format(X_train.shape))
#print('X_test shape：{}'.format(X_test.shape))
#print('y_train shape：{}'.format(y_train.shape))
#print('y_test shape：{}'.format(y_test.shape))
#print('\n====================')
#print('\n\n\n')

from sklearn.neighbors import KNeighborsClassifier
knn = KNeighborsClassifier(n_neighbors=1)
print('\n\n\n')
print('代码运行情况：')
print('===============\n')
knn.fit(X_train, y_train)
print(knn)
print('\n====================')
print('\n\n\n')
knn.fit(X_train, y_train)

print('\n\n\n')
print('代码运行情况：')
print('===============')
print('测试集得分：{:.2f}'.format(knn.score(X_test,y_test)))
print('\n====================')
print('\n\n\n')

import numpy as np
X_new = np.array([[13.2,2.77,2.51,18.5,96.6,1.04,2.55,0.57,1.47,6.2,1.05,
                   3.33,820]])
prediction = knn.predict(X_new)
print('\n\n\n')
print('代码的运行结果：')
print('======================\n')
print("预测新红酒的分类为：{}".format(wine_dataset['target_names'][prediction]))
print('\n===================')
print('\n\n\n')
