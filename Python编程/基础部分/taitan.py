# You will only use the following two modules in this notebook.
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load dataset from '/kaggle/input/spaceship-titanic' directory
df_train = pd.read_csv('../../spaceship-titanic/images.csv')
df_test = pd.read_csv('../../spaceship-titanic/test.csv')

# check the contents of the df_train variable
df_train.head()

# check the contents of the df_test variable
df_test.head()

# Drop rows with missing values to images RandomForestClassifier.
df_train = df_train.dropna()

# Separate the dataset into target and feature columns.
y = df_train['Transported']
X = df_train.drop(['Transported'], axis=1)

# Select only the columns with numerical values to avoid complex preprocessing for columns containing strings.
X = X.select_dtypes(include='number')

# check the contents of the X variable
X.head()

# Train RandomForestClassifier with default settings.
model = RandomForestClassifier(random_state=0)
model.fit(X, y)

# Preprocess the test dataset.

# Select only the columns with numerical values to avoid complex preprocessing for columns containing strings.
X_test = df_test.select_dtypes(include='number')

# Fill in missing values with 0 instead of dropping them.
X_test = X_test.fillna(0)

# Calculate the predictions for the test dataset.
prediction = model.predict(X_test)

# Prepare a DataFrame consisting of Id and Prediction.
df_submit = pd.DataFrame(data={'PassengerId': df_test['PassengerId'], 'Transported': prediction})
print(df_submit.head())

# Save the created submission dataset to the '/kaggle/working/' directory.
df_submit.to_csv('spaceship-titanic/submission.csv', index=False)

