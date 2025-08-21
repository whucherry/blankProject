import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split,cross_val_score,GridSearchCV
import joblib#封装加载模型
from sklearn.preprocessing import StandardScaler#标准化
from sklearn.preprocessing import LabelEncoder#编码
from sklearn.pipeline import Pipeline

"""
下次得记一下目前做到了什么程度，需要做什么样的作用，再次打开代码，我都不明白自己要做什么了
用了多特征联合，提升准确率到0.7855
下一步想要继续提高准确率
"""


#tatian预测人数，数据导入
data_train = pd.read_csv('/Users/jiangr/Desktop/spaceship-titanic/train.csv')
test = pd.read_csv('/Users/jiangr/Desktop/spaceship-titanic/test.csv')

#筛选空值、查看
null_values = data_train.isna().any()
null_values_sum = data_train.isna().sum()

# 空值处理：
#年龄的字段处理：
data_train['Age'].unique()
data_train.fillna({'Age':0}, inplace=True)

#目的地的字段处理：
data_train['Destination'].unique()
data_train.fillna({'Destination':'None'}, inplace=True)


#特征分析
df = pd.DataFrame(data_train)
#print(df.columns)
#年龄的分析
bins = [0,10,20,30,40,50,60,70,80]
labels = ['0-9','10-19','20-29','30-39','40-49','50-59','60-69','70-79']
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels, right=False)
grouped_age = df.groupby('AgeGroup')['Transported'].sum()
x_age = grouped_age.index
y_age = grouped_age.values
plt.bar(x_age,y_age,color = 'skyblue')
#plt.show()
#目的地的分析
grouped_destination = df.groupby('Destination')['Transported'].sum()
x_destination = grouped_destination.index
y_destination = grouped_destination.values
plt.bar(x_destination,y_destination,color='skyblue')
#plt.show()

#处理训练集NaN值
"""
df['CryoSleep_missing'] = df['CryoSleep'].isna()
df['CryoSleep'].fillna(True, inplace=True)
#print(df['CryoSleep'].isnull().sum())
"""

#分割成训练集和测试集、数据标准化
"""
针对数值类型进行标准化
scaler = StandardScaler()
X = df["Age"].values.reshape(-1,1)
X_scaled = scaler.fit_transform(X)

le = LabelEncoder()
X = le.fit_transform(df["CryoSleep"]).reshape(-1, 1)
y = df["Transported"].astype(float)
#计算正负样本数量
#print(y.value_counts(normalize=True))
X_train,X_test,y_train,y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    stratify=y,
    random_state=42
)
"""


#逻辑回归模型
"""
model = LogisticRegression()
"""
#决策树模型
"""
机器学习模型：决策树
model = DecisionTreeClassifier(max_depth=3, random_state=42)
"""
"""
#梯度提升树模型
model = XGBClassifier(
    objective='binary:logistic',
    n_estimators=100,
    max_depth=3,
    learning_rate=0.01,
    subsample=0.8,
    colsample_bytree=0.6,
    random_state=42,
    eval_metric='logloss'
)
"""
#计算xgb模型的最佳参数
"""
param_grid = {
    'max_depth': [3, 5, 7],
    'learning_rate': [0.01, 0.1, 0.2],
    'n_estimators': [100, 200, 300],
    'colsample_bytree': [0.6, 0.8, 1.0]
}

xgb_clf = XGBClassifier(use_label_encoder=False, eval_metric='mlogloss')
grid_search = GridSearchCV(estimator=xgb_clf, param_grid=param_grid, cv=5, scoring='accuracy')
grid_search.fit(X_train, y_train)

# 输出最优参数
print("Best Parameters:", grid_search.best_params_)
"""

#model.fit(X_train,y_train)

#数据特征相关性分析,越大越相关
#coef_df = pd.DataFrame({"Feature": df['CryoSleep'].to_frame().columns, "Coefficient": model.coef_[0]})
#print(coef_df.sort_values("Coefficient", ascending=False))
"""
PassengerId:6.666362e-08:非常弱相关 --
HomePlanet：0.236465:中等相关
CryoSleep:1.759876：强相关
Cabin:-0.000012：弱相关
Destination:-0.171615：中等相关
Age:-0.01:弱相关
VIP:-0.148668：中等相关
RoomService:-0.002045：弱相关
FoodCourt:0.000007：弱相关
ShoppingMall:-0.000294：弱相关
Spa:-0.001878：弱相关
VRDeck:-0.001723：弱相关
Name:-0.000006：弱相关 --
"""

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler, PowerTransformer

# Prepare training data features and target
X = df.drop(['PassengerId', 'Name', 'Transported'], axis=1)
y = df['Transported'].astype(int)

# Define features lists
numeric_features = ['Age', 'RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck']
categorical_features = ['HomePlanet', 'Destination']

# Build numeric and categorical transformers
numeric_transformer = Pipeline([
    ('power', PowerTransformer(method='yeo-johnson', standardize=False)),
    ('scaler', StandardScaler())
])
categorical_transformer = Pipeline([
    ('imputer', SimpleImputer(strategy='constant', fill_value='Missing')),
    ('onehot', OneHotEncoder(handle_unknown='ignore', sparse_output=False))
])

# Combine them into a column transformer
preprocessor = ColumnTransformer([
    ('num', numeric_transformer, numeric_features),
    ('cat', categorical_transformer, categorical_features)
])

#model
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score

model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', XGBClassifier(eval_metric='logloss', random_state=42))
])

# ---- Train/Validation Split and Model Evaluation ----
# Stratify by target to keep distribution balanced.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Fit the pipeline on the training data.
model.fit(X_train, y_train)

# Predict on validation data and calculate accuracy.
y_pred = model.predict(X_test)
val_accuracy = accuracy_score(y_test, y_pred)
print(f'Validation Accuracy: {val_accuracy:.4f}')

# Cross-validation for a robust performance estimate.
cv_scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')
print(f'Cross-Validation Accuracy: {np.mean(cv_scores):.4f} ± {np.std(cv_scores):.4f}')

"""
# 使用测试集进行预测
y_pred_scores = model.predict(X_test)

#交叉验证模型性能
scores = cross_val_score(model, X, y, cv=5)
print(f"交叉验证率：{scores}")

# 评估模型性能（计算准确率）
accuracy = accuracy_score(y_test, y_pred_scores)
print(f"模型准确率: {accuracy}")
"""

#封装模型
joblib.dump(model, 'trained_model.pkl')
loaded_model = joblib.load('trained_model.pkl')

df_test = pd.DataFrame(test)
"""
#使用训练好的模型预测
Age数据有缺失，进行处理
df_test.fillna({'Age':0}, inplace=True)
"""

X_test = test.drop(['PassengerId', 'Name'], axis=1)
test_preds = model.predict(X_test)
test_preds_str = ['True' if p == 1 else 'False' for p in test_preds]
submission = pd.DataFrame({'PassengerId': test['PassengerId'], 'Transported': test_preds_str})
submission.to_csv('submission.csv', index=False)

print("已完成")