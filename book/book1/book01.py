#numpy函数库的示例
'''import numpy
i = numpy.array([[13,14,520],[3,4,178]])
print("i:\n{}".format(i))'''

#scipy函数库的示例
import matplotlib.pyplot as plt
import numpy as np

'''import numpy as np
from scipy import sparse

matrix = np.eye(6)
sparse_matrix = sparse.csr_matrix(matrix)
print("对角矩阵：\n{}".format(matrix))
print("\nsparse存储的矩阵：\n{}".format(sparse_matrix))'''

#pandas函数库的示例
'''import pandas
#先创建一个同学个人信息的小数据集
dataset = {"Name":["小芋","小涵","小雨","小韩"],
        "City":["上海","广州","北京","杭州"],
        "Age":["18","22","24","30"],
        "Height":["163","172","159","161"]}
data_frame = pandas.DataFrame(dataset)
print(data_frame[data_frame.City!="北京"])
#显示所有不在北京的同学信息'''

#matplotlib函数库的示例
'''import matplotlib.pyplot as plt
x = np.linspace(-20,20,10)
y = x**3 + 2*x**2 + 6*x + 5
plt.plot(x,y,marker = "o")
plt.show()'''

'''#scikit-learn机器学习库c
from sklearn.datasets import make_blobs
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
#dataset = make_blobs(n_samples=200, centers =2,random_state=8)
#X,y = dataset
#plt.scatter(X[:,0],X[:,1],c=y,cmap=plt.cm.spring,edgecolor='k')
#plt.show()

#使用K最近邻算法拟合数据
import numpy as np
clf = KNeighborsClassifier()
clf.fit(X,y)

#下面的代码用于画图
x_min,x_max = X[:,0].min() -1,X[:,0].max() + 1
y_min,y_max = X[:,1].min() - 1,X[:,1].max() + 1
xx, yy = np.meshgrid(np.arange(x_min,x_max,.02),
                     np.arange(y_min,y_max,.02))
Z = clf.predict(np.c_[xx.ravel(),yy.ravel()])
Z = Z.reshape(xx.shape)
#plt.pcolormesh(xx,yy,Z,cmap=plt.cm.Pastell)
plt.scatter(X[:,0],X[:,1],c=y,cmap=plt.cm.spring,edgecolor='k')
plt.xlim(xx.min(),xx.max())
plt.ylim(yy.min(),yy.max())
plt.title("Classifier:KNN")

#plt.show()
plt.scatter(6.75,4.82,marker = '*',c = 'red',s=200)

#对新数据点进行判断
print('\n\n\n')
print('代码运行结果:')
print('============================')
print('新数据点的分类是：',clf.predict([[6.75,4.82]]))
print('============================')
print('\n\n\n')

#生成样本数为500，分类数为5的数据集
data2 = make_blobs(n_samples=500,centers=5,random_state=8)
X2,y2 = data2
#用散点图将数据集可视化
plt.scatter(X2[:,0],X2[:,1],c=y2,cmap=plt.cm.spring,edgecolors='k')
#plt.show()

clf = KNeighborsClassifier()
clf.fit(X2,y2)

#下面的代码用于画图
x_min,x_max = X2[:,0].min() - 1,X2[:,0].max() + 1
y_min,y_max = X2[:,1].min() - 1,X2[:,1].max() + 1
xx,yy = np.meshgrid(np.arange(x_min,x_max,.02),
                    np.arange(y_min,y_max,.02))
Z = clf.predict(np.c_[xx.ravel(),yy.ravel()])
Z = Z.reshape(xx.shape)
#plt.pcolormesh(xx,yy,Z,cmap=plt.cm.Pastel)
plt.scatter(X2[:,0],X2[:,1],c=y2,cmap=plt.cm.spring,edgecolors='k')
plt.xlim(xx.min(),xx.max())
plt.ylim(yy.min(),yy.max())
plt.title("Classifier:KNN")
plt.show()

#将模型的评分进行打印
print('\n\n\n')
print('代码运行结果:')
print('============================')
print('模型的正确率：{:.2f}'.format(clf.score(X2,y2)))
print('============================')
print('\n\n\n')
'''

'''#K最近邻算法的回归分析算法
from sklearn.datasets import make_regression
from sklearn.neighbors import KNeighborsRegressor

X, y = make_regression(n_features=1,n_informative=1,noise=50,random_state=8)
plt.scatter(X,y,c='orange',edgecolors='k')
#plt.show()

reg = KNeighborsRegressor()
#用KNN模型拟合数据
reg.fit(X,y)
z = np.linspace(-3,3,200).reshape(-1,1)
plt.scatter(X,y,c='orange',edgecolors='k')
plt.plot(z,reg.predict(z),c='k',linewidth=3)
#向图像添加标题
plt.title('KNN Regressor')
plt.show()

#给模型评分
print('\n\n\n')
print('代码运行结果：')
print("=================")
print('模型评分：{:.2f}'.format(reg.score(X,y)))
print("=======================")
print("\n\n\n")'''

'''#提高K最近邻算法的回归分析算法参数
from sklearn.neighbors import KNeighborsRegressor
from sklearn.datasets import make_regression

X, y = make_regression(n_features=1,n_informative=1,noise=50,random_state=8)
reg2 = KNeighborsRegressor(n_neighbors=2)
reg2.fit(X,y)
z = np.linspace(-3,3,200).reshape(-1,1)
plt.scatter(X,y,c='orange',edgecolors='k')
plt.plot(z,reg2.predict(z),c='k',linewidth = 3)
plt.title('KNN Regressor:n_neighbors = 2')
plt.show()

print('\n\n\n')
print('代码运行结果：')
print("=================")
print('模型评分：{:.2f}'.format(reg2.score(X,y)))
print("=======================")
print("\n\n\n")'''















