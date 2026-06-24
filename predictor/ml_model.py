import pandas as pd
from sklearn.preprocessing import MinMaxScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv('acceleration_labelled_data.csv')

df = df[df['Activity'] != 'unknown']
df = df.ffill()

features = ['Time Difference', 't', 'Lounge_AP', 'Upstairs_AP', 'Study_AP']

X = df[features]
y = df['Activity']

le = LabelEncoder()
y = le.fit_transform(y)

scaler = MinMaxScaler()
X = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

labels = list(le.classes_)

def predict_activity(data):
    data = scaler.transform([data])
    pred = model.predict(data)[0]
    return labels[pred]