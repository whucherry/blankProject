import matplotlib.pyplot as plt

#x_values = [1,2,3,4,5]
x_values = list(range(1,5001))
y_values = [x*x*x for x in x_values]
#15-2 设置颜色映射
plt.scatter(x_values,y_values,c=y_values,cmap=plt.cm.Reds,edgecolors='none',s=40)

#设置标题
plt.title("15-1 exercise",fontsize=24)
plt.xlabel("number",fontsize=10)
plt.ylabel("number cube",fontsize=10)
plt.show()