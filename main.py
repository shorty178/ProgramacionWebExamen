from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '')
        edad = request.form.get('edad', '')
        cantidad = request.form.get('cantidad', '')
        
        # Validar que todos los campos estén llenos
        if nombre and edad and cantidad:
            try:
                edad_int = int(edad)
                cantidad_int = int(cantidad)
                
                # Precio por tarro
                precio_unitario = 9000
                total_sin_descuento = cantidad_int * precio_unitario
                
                # Calcular descuento según edad
                descuento = 0
                if edad_int >= 18 and edad_int <= 30:
                    descuento = total_sin_descuento * 0.15
                elif edad_int > 30:
                    descuento = total_sin_descuento * 0.25
                # Si edad < 18, no hay descuento (descuento = 0)
                
                total_a_pagar = total_sin_descuento - descuento
                
                return render_template('ejercicio1.html', 
                                     nombre=nombre,
                                     edad=edad,
                                     cantidad=cantidad,
                                     total_sin_descuento=total_sin_descuento,
                                     descuento=descuento,
                                     total_a_pagar=total_a_pagar,
                                     mostrar_resultado=True)
            except ValueError:
                return render_template('ejercicio1.html', error="Por favor ingresa valores numéricos válidos")
        
        return render_template('ejercicio1.html', error="Por favor completa todos los campos")
    
    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre = request.form.get('nombre', '')
        contraseña = request.form.get('contraseña', '')
        
        # Usuarios registrados
        usuarios = {
            'juan': 'admin',
            'pepe': 'user'
        }
        
        # Validar credenciales
        if nombre in usuarios and usuarios[nombre] == contraseña:
            if nombre == 'juan':
                mensaje = f"Bienvenido Administrador {nombre}"
            else:
                mensaje = f"Bienvenido Usuario {nombre}"
            
            return render_template('ejercicio2.html', 
                                 nombre=nombre,
                                 mensaje=mensaje,
                                 mostrar_mensaje=True)
        else:
            return render_template('ejercicio2.html', 
                                 nombre=nombre,
                                 error="Usuario o contraseña incorrectos")
    
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)

