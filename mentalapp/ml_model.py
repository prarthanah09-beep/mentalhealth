import pickle

model = pickle.load(open("mental_model.pkl","rb"))

def predict(age,gender,family,work,benefits,care,anon,leave):

    gender_val = 1 if gender=="Male" else 0
    family_val = 1 if family=="Yes" else 0


    work_map={'Never':0,'Rarely':1,'Sometimes':2,'Often':3}
    benefits_map={'Yes':1,'No':0,"Don't know":2}
    care_map={'Yes':1,'No':0,'Not sure':2}
    anon_map={'Yes':1,'No':0,"Don't know":2}

    leave_map={
    'Very easy':0,
    'Somewhat easy':1,
    'Somewhat difficult':2,
    'Very difficult':3
    }


    prediction = model.predict([[
    age,
    gender_val,
    family_val,
    work_map[work],
    benefits_map[benefits],
    care_map[care],
    anon_map[anon],
    leave_map[leave]
    ]])


    if prediction[0]==1:
        return "High Mental Health Risk"
    else:
        return "Low Mental Health Risk"