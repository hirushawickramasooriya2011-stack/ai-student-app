from flask import Flask, render_template,request
import joblib


app = Flask(__name__)

# Load model
@app.route("/",methods=["GET","POST"])

def home():
    model = joblib.load("ai_model.pkl")
    result = ""

    if request.method == "POST":
        try:
            h = float(request.form["hours"])
            s = float(request.form["sleep"])
            r = float(request.form["revision"])

            prediction = model.predict([[h,s,r]])

            marks = int(prediction[0])

            if marks >= 50:
                result = f"Marks:{marks} (Pass)"

            else:
                result = f"Marks:{marks} (Fail)"
        except:
            result = "Invalid Input"
        
    return render_template("index.html",result=result)

if __name__ == "__main__":
    app.run()
