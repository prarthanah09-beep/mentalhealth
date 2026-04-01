import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


data = pd.read_csv("dataset/survey.csv")


data = data[
[
'Age',
'Gender',
'family_history',
'work_interfere',
'benefits',
'care_options',
'anonymity',
'leave',
'treatment'
]
]


data = data.dropna()


def clean_gender(g):

    g = str(g).lower()

    if 'male' in g:
        return 1
    elif 'female' in g:
        return 0
    else:
        return 2


data['Gender'] = data['Gender'].apply(clean_gender)


data['family_history'] = data['family_history'].map({'Yes':1,'No':0})


work_map = {'Never':0,'Rarely':1,'Sometimes':2,'Often':3}

data['work_interfere'] = data['work_interfere'].map(work_map)


data['benefits'] = data['benefits'].map({'Yes':1,'No':0,"Don't know":2})

data['care_options'] = data['care_options'].map({'Yes':1,'No':0,'Not sure':2})

data['anonymity'] = data['anonymity'].map({'Yes':1,'No':0,"Don't know":2})


leave_map = {
'Very easy':0,
'Somewhat easy':1,
'Somewhat difficult':2,
'Very difficult':3
}

data['leave'] = data['leave'].map(leave_map)


data['treatment'] = data['treatment'].map({'Yes':1,'No':0})


X = data.drop('treatment',axis=1)

y = data['treatment']


X_train,X_test,y_train,y_test = train_test_split(
X,y,test_size=0.2,random_state=42
)


model = RandomForestClassifier(n_estimators=150)

model.fit(X_train,y_train)


pickle.dump(model,open("mental_model.pkl","wb"))


print("Model saved as mental_model.pkl")