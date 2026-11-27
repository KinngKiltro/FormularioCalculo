from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/Ejercicio1', methods=['GET', 'POST'])
def Ejercicio1():
    nombre = None
    total_sin_descuento = None
    descuento = None
    total_pagar = None


    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['tarros'])


        precio_tarro = 9000
        total_sin_descuento = cantidad * precio_tarro

        if 18 <= edad <= 30:
            porcentaje = 0.15
        elif edad > 30:
            porcentaje = 0.25
        else:
            porcentaje = 0.0

        descuento = total_sin_descuento * porcentaje
        total_pagar = total_sin_descuento - descuento

    return render_template('F1.html', nombre=nombre,total_sin_descuento=total_sin_descuento,
                           descuento=descuento,total_pagar=total_pagar)


@app.route('/Ejercicio2', methods=['GET', 'POST'])
def Ejercicio2():
    mensaje = None

    if request.method == 'POST':
        usuario = request.form['Usuario']
        password = request.form['password']

        if usuario == 'Juan' and password == 'admin':
            mensaje = 'Bienvenido Administrador Juan'

        elif usuario == 'pepe' and password == 'user':
            mensaje = 'Bienvenido Usuario pepe'

        else:
                mensaje = 'Usuario o contraseña incorrectos'

    return render_template('F2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run()