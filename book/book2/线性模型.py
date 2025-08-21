'''
4.1.1
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5,5,100)
y = 0.5*x + 3
plt.plot(x,y,c='orange')
plt.title('Straight Line')
plt.show()'''
import matplotlib.pyplot as plt
import numpy as np

'''
4.1.2
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.datasets import make_regression
#X = [[1],[4]]
#X = [[1],[4],[3]]
#y = [3,5]
#y = [3,5,3]
X,y = make_regression(n_samples=50,n_features=1,n_informative=1,
                      noise=50,random_state=1)
#lr = LinearRegression().fit(X,y)
reg = LinearRegression()
reg.fit(X,y)
#z = np.linspace(0,5,20)
z = np.linspace(-3,3,200).reshape(-1,1)
#plt.scatter(X,y,s=80)
plt.scatter(X,y,c='b',s=60)
#plt.plot(z,lr.predict(z.reshape(-1,1)),c='k')
plt.plot(z,reg.predict(z),c='k')
plt.title('Straight Line')
plt.show()
#print('\n\n\n直线方程为：')
print('\n\n\n代码运行结果：')
print('============\n')
print('直线的系数是：{:.2f}'.format(reg.coef_[0]))
print('直线的截距是：{:.2f}'.format(reg.intercept_))
#print('y = {:.3f}'.format(lr.coef_[0]),'x','+{:.3f}'.format(lr.intercept_))
print('\n==========')
print('\n\n\n')
'''

'''
#4.2.1
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.datasets import make_regression
X,y = make_regression(n_samples=100,n_features=2,n_informative=2,random_state=38)
X_train,X_test,y_train,y_test = train_test_split(X,y,random_state=8)
lr = LinearRegression().fit(X_train,y_train)

print('\n\n\n代码运行结果：')
print('============\n')
print('lr.coef_：{}'.format(lr.coef_[:]))
print('lr.intercept_：{}'.format(lr.intercept_))
print('\n==========')
print('\n\n\n')

#4.2.2
print('\n\n\n代码运行结果：')
print('============\n')
print('训练数据集得分：{:.2f}'.format(lr.score(X_train,y_train)))
print('测试数据集得分：{:.2f}'.format(lr.score(X_test,y_test)))
print('\n==========')
print('\n\n\n')
'''
'''
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
X,y = load_diabetes().dataset,load_diabetes().target
X_train,X_test,y_train,y_test = train_test_split(X,y,random_state = 8)
lr = LinearRegression().fit(X_train,y_train)
print('\n\n\n代码运行结果：')
print('============\n')
print('训练数据集得分：{:.2f}'.format(lr.score(X_train,y_train)))
print('测试数据集得分：{:.2f}'.format(lr.score(X_test,y_test)))
print('\n==========')
print('\n\n\n')
'''

'''
#4.3.2
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
X,y = load_diabetes().dataset,load_diabetes().target
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
X_train,X_test,y_train,y_test = train_test_split(X,y,random_state = 8)
ridge = Ridge().fit(X_train,y_train)
ridge10 = Ridge(alpha=10).fit(X_train,y_train)
ridge01 = Ridge(alpha=0.1).fit(X_train,y_train)
lr = LinearRegression().fit(X_train,y_train)
#print('============\n')
#print('训练数据集得分：{:.2f}'.format(ridge01.score(X_train,y_train)))
#print('测试数据集得分：{:.2f}'.format(ridge01.score(X_test,y_test)))
#print('\n==========')
#print('\n\n\n')
#plt.plot(ridge.coef_,'s',label = 'Ridge alpha=1')
#plt.plot(ridge10.coef_,'^',label = 'Ridge alpha=10')
#plt.plot(ridge01.coef_,'v',label = 'Ridge alpha=0.1')
#plt.plot(lr.coef_,'o',label = 'linear regression')
#plt.xlabel("coeficient index")
#plt.ylabel("coeficient magnitude")
#plt.hlines(0,0,len(lr.coef_))
#plt.legend()
#plt.show()

from sklearn.model_selection import learning_curve,KFold
def plot_learning_curve(est,X,y):
    #将数据拆分20次，用来对模型进行评分
    training_set_size,train_scores,test_scores = learning_curve(est,X,y,train_sizes=
                                                                np.linspace(.1,1,20),
                                                                cv=KFold(20,shuffle=True,
                                                                         random_state=1))
    estimator_name = est.__class__.__name__
    line = plt.plot(training_set_size,train_scores.mean(axis=1),'--',label="training"+
                    estimator_name)
    plt.plot(training_set_size,test_scores.mean(axis=1),'-',
             label="test"+estimator_name,c=line[0].get_color())
    plt.xlabel("Training set size")
    plt.ylabel('Score')
    plt.ylim(0,1.1)

plot_learning_curve(Ridge(alpha=1),X,y)
plot_learning_curve(LinearRegression(), X, y)
plt.legend(loc=(0,1.05),ncol=2,fontsize = 11)
plt.show()
'''


#4.4.1\4.4.2\
from sklearn.linear_model import Lasso
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_diabetes
from sklearn.linear_model import Ridge
X,y = load_diabetes().data,load_diabetes().target
X_train,X_test,y_train,y_test = train_test_split(X,y,random_state = 8)
lasso = Lasso().fit(X_train,y_train)
lasso01 = Lasso(alpha=0.1,max_iter=100000).fit(X_train,y_train)
lasso00001 = Lasso(alpha=0.0001,max_iter=100000).fit(X_train,y_train)
ridge01 = Ridge(alpha=0.1).fit(X_train,y_train)
print('\n\n\n代码运行结果：')
print('============\n')
print('alpha=0.0001时套索回归在训练数据集的得分：{:.2f}'.format(lasso00001.score(X_train,y_train)))
#print('alpha=0.1时套索回归在训练数据集的得分：{:.2f}'.format(lasso01.score(X_train,y_train)))
#print('套索回归在训练数据集的得分：{:.2f}'.format(lasso.score(X_train,y_train)))
#print('套索回归在测试数据集的得分：{:.2f}'.format(lasso.score(X_test,y_test)))
print('alpha=0.0001时套索回归在测试数据集的得分：{:.2f}'.format(lasso00001.score(X_test,y_test)))
#print('alpha=0.1时套索回归在测试数据集的得分：{:.2f}'.format(lasso01.score(X_test,y_test)))
print('alpha=0.0001时套索回归使用的特征数：{}'.format(np.sum(lasso00001.coef_!=0)))
#print('套索回归使用的特征数：{}'.format(np.sum(lasso.coef_!=0)))
#print('alpha=0.1时套索回归使用的特征数：{}'.format(np.sum(lasso01.coef_!=0)))
print('\n==========')
print('\n\n\n')

plt.plot(lasso.coef_,'s',label = 'Lasso alpha=1')
plt.plot(lasso01.coef_,'^',label = 'Lasso alpha=0.1')
plt.plot(lasso00001.coef_,'v',label = 'Lasso alpha=0.0001')
plt.plot(ridge01.coef_,'o',label = 'Ridge alpha=0.1')
plt.legend(ncol=2,loc=(0,1.05))
plt.ylim(-1250,1000)
plt.xlabel("coeficient index")
plt.ylabel("coeficient magnitude")
#plt.hlines(0,0,len(lr.coef_))
plt.show()







