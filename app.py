from flask import Flask,render_template
app = Flask (__name__)

@app.route("/")
def homepage() :
    return render_template('index.html')

@app.route('/')
def progetto():
    return render_template('progetto.html')

@app.route('/')
def q1():
    return render_template('quadro1.html')

@app.route('/')
def q2():
    return render_template('quadro2.html')

@app.route('/')
def q3():
    return render_template('quadro3.html')




if __name__ =='__main__':
    app.run(debug=True)