from flask import Flask,render_template,request
app=Flask(__name__)
@app.route('/loan')
def g():
    return render_template("pred.html")
@app.route('/loanpost',methods=['POST'])
def predpost():
    income= request.form['g']
    cred= request.form['h']
    loanamt=request.form['i']
    empyear=request.form['j']

    import pandas as pd
    data=pd.read_csv("loan.csv")
    features=data[['income','cred','loanamt','empyear']]
    labels=data['approval']
    from sklearn.ensemble import RandomForestClassifier
    model=RandomForestClassifier()
    model.fit(features,labels)
    newdata=[[float(income),float(cred),float(loanamt),float(empyear)]]
    result=model.predict(newdata)
    return render_template("pred.html",s=result[0])
app.run(port=3002)  