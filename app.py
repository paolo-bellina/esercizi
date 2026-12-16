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

@app.route('/quadri/<q>')
def quadri(q):
    if q==1:
        tit='1'
        costo='150'
        img='q1.jpg'
        descr='.'
        quadro=render_template("quadro.html",tit=tit,costo=costo,img=img,descr=descr)
   
    return quadro





if __name__ =='__main__':
    app.run(debug=True)