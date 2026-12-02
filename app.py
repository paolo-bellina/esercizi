from flask import Flask,render_template
app = Flask (__name__)

@app.route("/")
def homepage() :
    return render_template('index.html')

@app.route('/progetto')
def progetto():
    return render_template('progetto.html')

@app.route('/q1')
def q1():
    return render_template('quadro1.html')

@app.route('/q2')
def q2():
    return render_template('quadro2.html')

@app.route('/q3')
def q3():
    return render_template('quadro3.html')

@app.route('/quadri/<quadro>')
def quadri():
    quadro=int(input('seleziona il quadro:'))
    if quadro==1:
        return render_template('quadro1.html')
    if quadro==2:
        return render_template('quadro2.html')
    if quadro==3:
        return render_template('quadro3.html')
    if quadro>3:
        return print('i quadri sono solo 3')




if __name__ =='__main__':
    app.run(debug=True)