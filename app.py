from flask import Flask,render_template
app = Flask (__name__)



@app.route("/")
def homepage() :
    return render_template('index.html')

@app.route('/progetto')
def progetto():
    lista=[1,2,3]
    return render_template('progetto.html', nomi_quadri=lista)

@app.route('/q1')
def q1():
    return render_template('quadro1.html')

@app.route('/q2')
def q2():
    return render_template('quadro2.html')

@app.route('/q3')
def q3():
    return render_template('quadro3.html')

@app.route('/quadri')
def quadri( nomi_quadri=list[1,2,3]):
    for k in nomi_quadri:
        if k==1:
            quadro=render_template("quadro1.html")
        elif k==2:
            quadro=render_template("quadro2.html")
        elif k==3:
            quadro=render_template("quadro3.html")
    return quadro





if __name__ =='__main__':
    app.run(debug=True)