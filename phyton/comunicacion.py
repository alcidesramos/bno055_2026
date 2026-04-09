import serial
import serial.tools.list_ports
import threading
import tkinter as tk
from tkinter import ttk


class Comunicacion_ARZ:

    def __init__(self, debug=False):

        self.debug = debug 

        
        # CONFIGURACION SERIAL
        
        self.ser = None
        self.hilo = None
        self.corriendo = False
        self.buffer = []

        self.puerto = None
        self.baudios = 115200
        self.paridad = "NONE"

        
        # MENU
        
        self.root = tk.Tk()
        self.root.title("Comunicación Serial")

        self._crear_menu()

        # INDICADOR DE ESTADO
        self.lbl_estado = tk.Label(
            self.root,
            text="● Desconectado",
            fg="red",
            bg="#121212",
            font=("Consolas", 10, "bold")
        )
        self.lbl_estado.pack(anchor="ne", padx=10, pady=5)

        self.root.configure(bg="#121212")

        
        # DEBUG (TERMINAL)
        
        if self.debug:

            self.texto = tk.Text(self.root, height=20, width=60)
            self.texto.pack()

            self.entry = tk.Entry(self.root)
            self.entry.pack(fill="x")

            self.btn_enviar = tk.Button(self.root, text="Enviar", command=self.enviar)
            self.btn_enviar.pack()

   
    # MENU
   
    def _crear_menu(self):

        barra = tk.Menu(self.root)

        menu = tk.Menu(barra, tearoff=0)
        menu.add_command(label="Configurar", command=self.configurar)
        menu.add_command(label="Abrir", command=self.abrir)
        menu.add_command(label="Cerrar", command=self.cerrar)

        barra.add_cascade(label="Serial", menu=menu)
        self.root.config(menu=barra)

    # -----------------------------
    # ACTUALIZAR ESTADO (LED)
    # -----------------------------
    def _actualizar_estado(self, conectado):

        if conectado:
            self.lbl_estado.config(text="● Conectado", fg="lime")
        else:
            self.lbl_estado.config(text="● Desconectado", fg="red")

    # -----------------------------
    # LISTAR PUERTOS
    # -----------------------------
    def listar_puertos(self):
        puertos = serial.tools.list_ports.comports()
        return [p.device for p in puertos]

   
    # CONFIGURAR
    
    def configurar(self):

        win = tk.Toplevel(self.root)
        win.title("Configuración")

        tk.Label(win, text="Puerto").pack()
        puertos = self.listar_puertos()
        combo_puerto = ttk.Combobox(win, values=puertos)
        combo_puerto.pack()

        tk.Label(win, text="Baudios").pack()
        combo_baud = ttk.Combobox(win, values=[9600, 19200, 38400, 57600, 115200])
        combo_baud.set("115200")
        combo_baud.pack()

        tk.Label(win, text="Paridad").pack()
        combo_paridad = ttk.Combobox(win, values=["NONE", "EVEN", "ODD"])
        combo_paridad.set("NONE")
        combo_paridad.pack()

        def guardar():
            self.puerto = combo_puerto.get()
            self.baudios = int(combo_baud.get())
            self.paridad = combo_paridad.get()
            win.destroy()

        tk.Button(win, text="Guardar", command=guardar).pack()

   
    # ABRIR PUERTO
    
    def abrir(self):

        mapa_p = {
            "NONE": serial.PARITY_NONE,
            "EVEN": serial.PARITY_EVEN,
            "ODD": serial.PARITY_ODD
        }

        try:
            self.ser = serial.Serial(
                port=self.puerto,
                baudrate=self.baudios,
                parity=mapa_p[self.paridad],
                timeout=0.01
            )

            self.corriendo = True

            self.hilo = threading.Thread(target=self._leer, daemon=True)
            self.hilo.start()

            self._log("Puerto abierto")
            self._actualizar_estado(True)

        except Exception as e:
            self._log(f"Error: {e}")
            self._actualizar_estado(False)

   
    # CERRAR PUERTO
    
    def cerrar(self):

        self.corriendo = False

        if self.ser and self.ser.is_open:
            self.ser.close()

        self._log("Puerto cerrado")
        self._actualizar_estado(False)

    # -----------------------------
    # LEER (HILO)
    # -----------------------------
    def _leer(self):
        while self.corriendo and self.ser and self.ser.is_open:
            try:
                # leo solo ultimo dato
                if self.ser.in_waiting > 0:
                    data = self.ser.readline().decode('utf-8', errors='ignore').strip()
                    if data:
                        # limita buffer
                        if len(self.buffer) > 10:
                            self.buffer.pop(0)
                        self.buffer.append(data)
                        self._log(data)
            except:
                break

        # Si sale del loop → desconectado
        self._actualizar_estado(False)

   
    # ENVIAR (DEBUG)
   
    def enviar(self):

        if self.ser and self.ser.is_open and self.debug:

            dato = self.entry.get()
            self.ser.write((dato + "\n").encode())

            self._log(f"> {dato}")
            self.entry.delete(0, tk.END)

    
    # LOG
   
    def _log(self, mensaje):

        if self.debug:
            self.texto.insert(tk.END, mensaje + "\n")
            self.texto.see(tk.END)
        else:
            print(mensaje)

  
    # OBTENER TRAMA
    
    def obtener_trama(self):
        if self.buffer:
            # Tomamos el ÚLTIMO dato recibido (el más nuevo)
            ultima_trama = self.buffer[-1]
            # Vaciamos todo el buffer para que no se acumule basura
            self.buffer.clear()
            return ultima_trama
        return None
    
    # RUN
  
    def ejecutar(self):
        self.root.mainloop()