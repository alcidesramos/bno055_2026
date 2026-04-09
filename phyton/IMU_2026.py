from comunicacion import Comunicacion_ARZ
from instrumentos import HorizontePro, BrujulaPro


import tkinter as tk

app = Comunicacion_ARZ(debug=False)
#inicio variables
pitch=0
roll=0
yaw=0
app.root.geometry("1000x600")
app.root.minsize(900, 500)


main_frame = tk.Frame(app.root, bg="#121212")
main_frame.pack(fill="both", expand=True)

# Grid
main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)
main_frame.rowconfigure(0, weight=1)

#intrumento
horizonte = HorizontePro(main_frame, size=250)
horizonte.grid(row=0, column=0, padx=20, pady=20)

brujula = BrujulaPro(main_frame, size=250)
brujula.grid(row=0, column=1, padx=20, pady=20)


# DECODIFICO LA TRAMA

def procesar_trama(trama):
    global pitch, roll, yaw
    try:
        # Validar inicio y fin
        
        if "INI=" in trama and "*" in trama:
            
            # Extraer datos entre INI=y/y/y *
            datos = trama.split("INI=")[1].split("*")[0]
         
            # Separar por /
            valores = datos.split("/")
           
            # COLCOCAR CUANTOS ESPERA( 3 valores): LED / VAL / TEMP
            if len(valores) >= 3:
            
                # valores
                pitch = float(valores[0])
                roll= float(valores[1])
                yaw= float(valores[2])
                if yaw < 0:
                    yaw = yaw + 360.0
    except:
        pass


# LOOP

def actualizar():
    horizonte.actualizar(pitch,roll)
    brujula.actualizar(yaw)
               

    trama = app.obtener_trama()

    if trama:
        print("Rx:", trama)
        procesar_trama(trama)
       

    app.root.after(20, actualizar)

actualizar()


# INICIAR
app.ejecutar()