import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
import pandas as pd
from sklearn.preprocessing import LabelEncoder#编码
from sklearn.ensemble import RandomForestClassifier

#绘制模型的学习曲线

# 1. 固定划分数据集（80%训练，20%验证）
data_train = pd.read_csv('/Users/jiangr/Desktop/spaceship-titanic/train.csv')
df = pd.DataFrame(data_train)

le = LabelEncoder()
X = le.fit_transform(df["CryoSleep"]).reshape(-1, 1)
y = df["Transported"].astype(float)
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# 2. 准备存储准确率的列表
train_sizes = [0.1, 0.3, 0.5, 0.7, 0.9, 1.0]  # 使用固定比例点
train_scores = []
val_scores = []

# 3. 逐步增加训练数据量
for size in train_sizes:
    # 取子集（例如 size=0.5 表示用50%的训练数据）
    X_sub = X_train[:int(size * len(X_train))]
    y_sub = y_train[:int(size * len(y_train))]

    # 快速训练模型（保持参数简单）
    #model = XGBClassifier(n_estimators=100)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_sub, y_sub)

    # 计算准确率
    train_acc = model.score(X_sub, y_sub)
    val_acc = model.score(X_val, y_val)

    train_scores.append(train_acc)
    val_scores.append(val_acc)

x = [i for i in df["CryoSleep"][0:8000]]
y = [j for j in df["Transported"][0:8000]]
plt.scatter(x,y)
#plt.show()
#它不太适合逻辑回归这个方法

# 4. 绘制曲线（超简单版）
plt.figure(figsize=(8, 5))
plt.plot(train_sizes, train_scores, 'bo-', label='Training Accuracy')
plt.plot(train_sizes, val_scores, 'ro-', label='Validation Accuracy')
plt.xlabel('Training Data Proportion')
plt.ylabel('Accuracy')
plt.title('Learning Curve')
plt.legend()
plt.grid(True)
plt.show()