import tkinter as tk
import math


# HORIZONTE ARTIFICIAL PRO

class HorizontePro(tk.Canvas):
    def __init__(self, parent, size=220, **kwargs):
        super().__init__(parent, width=size, height=size + 50, bg="#121212", highlightthickness=0, **kwargs)
        self.size = size
        self.centro = size / 2
        self.radio = (size / 2) * 0.85
        
    def rotar_punto(self, x, y, ang_rad):
        xr = x * math.cos(ang_rad) - y * math.sin(ang_rad)
        yr = x * math.sin(ang_rad) + y * math.cos(ang_rad)
        return xr + self.centro, yr + self.centro

    def actualizar(self, pitch, roll):
        self.delete("all")
        roll_rad = math.radians(roll)
        offset_p = pitch * 2.2 
        ancho_p = self.radio * 3 
        alto_p = self.radio * 3

        p_cielo = [(-ancho_p, -alto_p + offset_p), (ancho_p, -alto_p + offset_p), (ancho_p, 0 + offset_p), (-ancho_p, 0 + offset_p)]
        c_cielo = []
        for x, y in p_cielo:
            xr, yr = self.rotar_punto(x, y, roll_rad)
            c_cielo.extend([xr, yr])
        self.create_polygon(c_cielo, fill="#1e3a8a", outline="") 

        p_tierra = [(-ancho_p, 0 + offset_p), (ancho_p, 0 + offset_p), (ancho_p, alto_p + offset_p), (-ancho_p, alto_p + offset_p)]
        c_tierra = []
        for x, y in p_tierra:
            xr, yr = self.rotar_punto(x, y, roll_rad)
            c_tierra.extend([xr, yr])
        self.create_polygon(c_tierra, fill="#451a03", outline="") 

        hx1, hy1 = self.rotar_punto(-ancho_p, offset_p, roll_rad)
        hx2, hy2 = self.rotar_punto(ancho_p, offset_p, roll_rad)
        self.create_line(hx1, hy1, hx2, hy2, fill="white", width=2)

        for i in range(-40, 41, 10):
            if i == 0: continue
            y_linea = -i * 2.2 + offset_p 
            ancho_marca = 30 if i % 20 == 0 else 15
            x1, y1 = self.rotar_punto(-ancho_marca, y_linea, roll_rad)
            x2, y2 = self.rotar_punto(ancho_marca, y_linea, roll_rad)
            if abs(y_linea) < self.radio:
                self.create_line(x1, y1, x2, y2, fill="white", width=1)
                if i % 20 == 0:
                    tx, ty = self.rotar_punto(-ancho_marca - 12, y_linea, roll_rad)
                    self.create_text(tx, ty, text=str(abs(i)), fill="white", font=("Arial", 7))

        self.create_oval(self.centro-self.radio-100, self.centro-self.radio-100, self.centro+self.radio+100, self.centro+self.radio+100, outline="#121212", width=200)
        self.create_oval(self.centro-self.radio, self.centro-self.radio, self.centro+self.radio, self.centro+self.radio, outline="#000000", width=6)
        self.create_oval(self.centro-self.radio, self.centro-self.radio, self.centro+self.radio, self.centro+self.radio, outline="#333333", width=2)
        
        self.create_line(self.centro-50, self.centro, self.centro-15, self.centro, fill="#f1c40f", width=3)
        self.create_line(self.centro+15, self.centro, self.centro+50, self.centro, fill="#f1c40f", width=3)
        self.create_polygon([self.centro-5, self.centro+10, self.centro+5, self.centro+10, self.centro, self.centro], fill="#f1c40f")

        self.create_text(self.centro, self.size + 15, text=f"PITCH: {pitch:+.1f}°", fill="#00ff00", font=("Consolas", 10, "bold"))
        self.create_text(self.centro, self.size + 30, text=f"ROLL: {roll:+.1f}°", fill="#00ff00", font=("Consolas", 10, "bold"))


#  BRÚJULA 

class BrujulaPro(tk.Canvas):
    def __init__(self, parent, size=220, **kwargs):
        super().__init__(parent, width=size, height=size + 50, bg="#121212", highlightthickness=0, **kwargs)
        self.size = size
        self.centro = size / 2
        self.radio = (size / 2) * 0.85

    def actualizar(self, rumbo):
        self.delete("all")
        rumbo_rad = math.radians(-rumbo)
        self.create_oval(self.centro-self.radio, self.centro-self.radio, self.centro+self.radio, self.centro+self.radio, fill="#181818", outline="#333333", width=2)
        for i in range(0, 360, 10):
            ang_final = math.radians(i - 90) + rumbo_rad
            ext_x = self.centro + self.radio * math.cos(ang_final)
            ext_y = self.centro + self.radio * math.sin(ang_final)
            largo, color, ancho = (15, "#FFFFFF", 2) if i % 30 == 0 else (8, "#777777", 1)
            int_x = self.centro + (self.radio - largo) * math.cos(ang_final)
            int_y = self.centro + (self.radio - largo) * math.sin(ang_final)
            self.create_line(ext_x, ext_y, int_x, int_y, fill=color, width=ancho)
            if i % 30 == 0 and i != 0:
                tx = self.centro + (self.radio - 30) * math.cos(ang_final)
                ty = self.centro + (self.radio - 30) * math.sin(ang_final)
                self.create_text(tx, ty, text=str(i), fill="#FFFFFF", font=("Arial", 8))
        puntos = [("N", 0, "#FF3333"), ("E", 90, "#FFCC00"), ("S", 180, "#FFCC00"), ("W", 270, "#FFCC00")]
        for txt, ang, color in puntos:
            ang_f = math.radians(ang - 90) + rumbo_rad
            self.create_text(self.centro + (self.radio - 52) * math.cos(ang_f), self.centro + (self.radio - 52) * math.sin(ang_f), text=txt, fill=color, font=("Consolas", 20, "bold"))
        self.create_rectangle(self.centro-45, self.size+5, self.centro+45, self.size+42, fill="#000000", outline="#00FFFF", width=2)
        self.create_text(self.centro, self.size + 24, text=f"{int(rumbo):03}°", fill="#00FFFF", font=("Consolas", 18, "bold"))


#  GAUGE VERTICAL 

class GaugeVerticalPro(tk.Canvas):
    def __init__(self, parent, label="BAT", min_val=0, max_val=100, unit="V", width=80, height=250, **kwargs):
        super().__init__(parent, width=width, height=height, bg="#121212", highlightthickness=0, **kwargs)
        self.label, self.min_val, self.max_val, self.unit = label, min_val, max_val, unit
        self.bar_h = height - 80
        self.x_c, self.y_b = width / 2, height - 40

    def actualizar(self, valor):
        self.delete("all")
        v = max(self.min_val, min(self.max_val, valor))
        porc = (v - self.min_val) / (self.max_val - self.min_val)
        color = "#ff3333" if porc < 0.2 else "#f10505" if porc < 0.5 else "#f50f0f"
        self.create_rectangle(self.x_c-15, self.y_b-self.bar_h-5, self.x_c+15, self.y_b+5, fill="#1a1a1a", outline="#333333")
        for i in range(6):
            val = self.min_val + (i * (self.max_val - self.min_val) / 5)
            y = self.y_b - (i * (self.bar_h / 5))
            self.create_text(self.x_c + 30, y, text=f"{val:.1f}", fill="gray", font=("Arial", 7))
        self.create_rectangle(self.x_c-12, self.y_b-(porc*self.bar_h), self.x_c+12, self.y_b, fill=color, outline="")
        self.create_text(self.x_c, 15, text=self.label, fill="white", font=("Consolas", 10, "bold"))
        self.create_text(self.x_c, self.y_b + 25, text=f"{valor:.1f} {self.unit}", fill=color, font=("Consolas", 10, "bold"))


#GAUGE ANÁLOGO PRO 

class GaugeAnalogoPro(tk.Canvas):
    def __init__(self, parent, label="RPM", min_val=0, max_val=5000, unit="RPM", width=280, height=200, **kwargs):
        super().__init__(parent, width=width, height=height, bg="#121212", highlightthickness=0, **kwargs)
        self.label, self.min_val, self.max_val, self.unit = label, min_val, max_val, unit
        self.centro_x = width / 2
        self.centro_y = height * 0.78 
        self.radio = (width / 2) * 0.75
        
    def actualizar(self, valor):
        self.delete("all")
        
        # Configuración de ángulos (270 grados de recorrido total)
        ang_inicio = 225  
        ang_fin = -45     
        extension_total = ang_fin - ang_inicio 
        
        v = max(self.min_val, min(self.max_val, valor))
        porcentaje = (v - self.min_val) / (self.max_val - self.min_val)
        
        # 1. Fondo del arco (Gris oscuro)
        self.create_arc(self.centro_x - self.radio, self.centro_y - self.radio,
                        self.centro_x + self.radio, self.centro_y + self.radio,
                        start=ang_inicio, extent=extension_total,
                        outline="#222222", style="arc", width=14)

        # 2. ZONA ROJA FIJA (Del 85% al 100%)
        # Calculamos donde empieza el 85% del recorrido
        ext_roja = extension_total * 0.15 
        self.create_arc(self.centro_x - self.radio, self.centro_y - self.radio,
                        self.centro_x + self.radio, self.centro_y + self.radio,
                        start=ang_fin - ext_roja, extent=ext_roja,
                        outline="#660000", style="arc", width=14)

        # 3. Arco de progreso dinámico
        color_progreso = "#00ff00" if porcentaje < 0.7 else "#ffcc00" if porcentaje < 0.85 else "#ff0000"
        self.create_arc(self.centro_x - self.radio, self.centro_y - self.radio,
                        self.centro_x + self.radio, self.centro_y + self.radio,
                        start=ang_inicio, extent=porcentaje * extension_total,
                        outline=color_progreso, style="arc", width=14)

        # 4. Escala (Ticks y Números)
        pasos = 5
        for i in range(pasos + 1):
            val_tick = self.min_val + (i * (self.max_val - self.min_val) / pasos)
            ang_rad = math.radians(ang_inicio + (i * (extension_total / pasos)))
            
            # Líneas de escala
            x1, y1 = self.centro_x + (self.radio-18)*math.cos(ang_rad), self.centro_y - (self.radio-18)*math.sin(ang_rad)
            x2, y2 = self.centro_x + (self.radio+8)*math.cos(ang_rad), self.centro_y - (self.radio+8)*math.sin(ang_rad)
            self.create_line(x1, y1, x2, y2, fill="white", width=2)
            
            # Números (ajustados para no chocar con el arco)
            tx, ty = self.centro_x + (self.radio+28)*math.cos(ang_rad), self.centro_y - (self.radio+28)*math.sin(ang_rad)
            txt = f"{int(val_tick)}" if val_tick >= 10 else f"{val_tick:.1f}"
            self.create_text(tx, ty, text=txt, fill="#AAAAAA", font=("Arial", 8, "bold"))

        # 5. Aguja con eje central
        ang_aguja = math.radians(ang_inicio + (porcentaje * extension_total))
        self.create_line(self.centro_x, self.centro_y, 
                        self.centro_x + (self.radio - 5) * math.cos(ang_aguja), 
                        self.centro_y - (self.radio - 5) * math.sin(ang_aguja), 
                        fill="#ff3333", width=3, arrow=tk.LAST)
        self.create_oval(self.centro_x-8, self.centro_y-8, self.centro_x+8, self.centro_y+8, fill="#444", outline="white")

        # 6. Textos de telemetría
        self.create_text(self.centro_x, self.centro_y + 25, text=f"{valor:.1f}", fill="#00ffff", font=("Consolas", 16, "bold"))
        self.create_text(self.centro_x, self.centro_y + 42, text=self.unit, fill="gray", font=("Consolas", 10))
        self.create_text(self.centro_x, self.centro_y - 45, text=self.label, fill="white", font=("Consolas", 11, "bold"))

        
# LED 

class LedIndicadorPro(tk.Canvas):
    def __init__(self, parent, label="STATUS", size=50, **kwargs):
        super().__init__(parent, width=size + 10, height=size + 40, bg="#121212", highlightthickness=0, **kwargs)
        self.size = size
        self.centro = (size + 10) / 2
        self.radio = size / 2.5
        self.label = label
        
       #COLORES
        self.colores = {
            "green":  {"on": "#00ff00", "off": "#004400", "glow": "#22ff22"},
            "red":    {"on": "#ff0000", "off": "#440000", "glow": "#ff2222"},
            "yellow": {"on": "#ffff00", "off": "#444400", "glow": "#ffff22"},
            "blue":   {"on": "#0000ff", "off": "#000044", "glow": "#2222ff"},
            "gray":   {"on": "#aaaaaa", "off": "#333333", "glow": "#cccccc"}
        }
        self.estado = False
        self.color_actual = "green"

    def actualizar(self, estado, color="green"):
        """
        estado: True (encendido) / False (apagado)
        color: "green", "red", "yellow", "blue"
        """
        self.delete("all")
        self.estado = estado
        self.color_actual = color
        
        cfg = self.colores.get(color, self.colores["green"])
        color_final = cfg["on"] if estado else cfg["off"]
        
        # 1. Borde metálico 
        self.create_oval(self.centro - self.radio - 2, self.centro - self.radio - 2,
                        self.centro + self.radio + 2, self.centro + self.radio + 2,
                        fill="#333333", outline="#555555", width=2)

        # 2. Cuerpo del LED
        self.create_oval(self.centro - self.radio, self.centro - self.radio,
                        self.centro + self.radio, self.centro + self.radio,
                        fill=color_final, outline="#111111", width=1)

        # 3. Efecto de brillo (Glow) si está encendido
        if estado:
            # Brillo interno (Reflejo en la parte superior izquierda)
            self.create_oval(self.centro - self.radio/1.5, self.centro - self.radio/1.5,
                            self.centro, self.centro,
                            fill=cfg["glow"], outline="", stipple="gray50")
            
            # Pequeño punto blanco (Reflejo de lente)
            self.create_oval(self.centro - self.radio/2, self.centro - self.radio/2,
                            self.centro - self.radio/4, self.centro - self.radio/4,
                            fill="white", outline="")

        # 4. Etiqueta de texto
        self.create_text(self.centro, self.size + 20, text=self.label, 
                         fill="white", font=("Consolas", 9, "bold"))
        

# 6. SWITCH DESLIZABLE PRO (PARÁMETRIZABLE)

class SwitchPro(tk.Canvas):
    def __init__(self, parent, label="POWER", parametro="sw", command=None, width=70, height=35, **kwargs):
        super().__init__(parent, width=width + 30, height=height + 60, bg="#121212", highlightthickness=0, **kwargs)
        self.label = label
        self.parametro = parametro  # Nuevo: Almacena el nombre del parámetro (ej: "sw", "pump", "led")
        self.command = command
        self.estado = False 
        
        self.w = width
        self.h = height
        self.centro_x = (width + 30) / 2
        self.centro_y = height / 2 + 35  
        
        self.color_on = "#4ade80"
        self.color_glow = "#22ff22"
        self.color_off = "#333333"
        self.color_slider = "#FFFFFF"
        self.color_borde = "#444444"
        
        self.bind("<Button-1>", self.toggle)
        self.dibujar()

    def dibujar(self):
        self.delete("all")
        
        x1, y1 = self.centro_x - self.w/2, self.centro_y - self.h/2
        x2, y2 = self.centro_x + self.w/2, self.centro_y + self.h/2
        radius = self.h / 2
        
        bg_color = self.color_on if self.estado else self.color_off
        
        # 1. Fondo (Cápsula)
        self.create_oval(x1, y1, x1 + self.h, y2, fill=bg_color, outline=self.color_borde)
        self.create_oval(x2 - self.h, y1, x2, y2, fill=bg_color, outline=self.color_borde)
        self.create_rectangle(x1 + radius, y1, x2 - radius, y2, fill=bg_color, outline=bg_color)
        self.create_line(x1 + radius, y1, x2 - radius, y1, fill=self.color_borde)
        self.create_line(x1 + radius, y2, x2 - radius, y2, fill=self.color_borde)

        # 2. Brillo (Glow)
        if self.estado:
            g_margin = 3
            gx1, gy1 = x1 + g_margin, y1 + g_margin
            gx2, gy2 = x2 - g_margin, y2 - g_margin
            g_radius = (self.h - (g_margin * 2)) / 2
            self.create_oval(gx1, gy1, gx1 + (self.h - g_margin*2), gy2, fill=self.color_glow, outline="", stipple="gray50")
            self.create_oval(gx2 - (self.h - g_margin*2), gy1, gx2, gy2, fill=self.color_glow, outline="", stipple="gray50")
            self.create_rectangle(gx1 + g_radius, gy1, gx2 - g_radius, gy2, fill=self.color_glow, outline="", stipple="gray50")

        # 3. Slider
        s_margin = 4
        r_slider_diametro = self.h - (s_margin * 2)
        sx1 = (x2 - r_slider_diametro - s_margin) if self.estado else (x1 + s_margin)
        self.create_oval(sx1, y1 + s_margin, sx1 + r_slider_diametro, y2 - s_margin, fill=self.color_slider, outline="#999999")

        # 4. LABEL
        self.create_text(self.centro_x, 15, text=self.label, fill="white", font=("Consolas", 10, "bold"))

    def toggle(self, event=None):
        self.estado = not self.estado
        self.dibujar()
        if self.command:
            # Ahora enviamos el string formateado igual que el slider
            valor_binario = 1 if self.estado else 0
            mensaje = f"{self.parametro}={valor_binario}/"
            self.command(mensaje)


# SLIDER HORIZONTAL 

class SliderPro(tk.Canvas):
    def __init__(self, parent, label="VELOCIDAD", parametro="velo", min_val=0.0, max_val=100.0, command=None, width=200, **kwargs):
        super().__init__(parent, width=width + 40, height=80, bg="#121212", highlightthickness=0, **kwargs)
        self.label = label
        self.parametro = parametro
        self.min_val = min_val
        self.max_val = max_val
        self.command = command
        
        self.width_rail = width
        self.valor_actual = min_val
        self.centro_x = (width + 40) / 2
        
        # Coordenadas del riel
        self.x_start = 20
        self.x_end = 20 + width
        self.y_rail = 50
        
        # Colores neón
        self.color_accent = "#4ade80" 
        self.color_rail = "#333333"
        
        # Eventos de ratón
        self.bind("<B1-Motion>", self.on_click)
        self.bind("<Button-1>", self.on_click)
        
        self.dibujar()

    def dibujar(self):
        self.delete("all")
        
        # 1. Label superior y valor actual
        self.create_text(self.x_start, 15, text=self.label, fill="white", font=("Consolas", 10, "bold"), anchor="w")
        self.create_text(self.x_end, 15, text=f"{self.valor_actual:.2f}", fill=self.color_accent, font=("Consolas", 10, "bold"), anchor="e")

        # 2. Riel de fondo
        self.create_line(self.x_start, self.y_rail, self.x_end, self.y_rail, fill=self.color_rail, width=6, capstyle="round")
        
        # 3. Riel activo (Progreso neón)
        porcentaje = (self.valor_actual - self.min_val) / (self.max_val - self.min_val)
        x_fill = self.x_start + (porcentaje * self.width_rail)
        if x_fill > self.x_start:
            self.create_line(self.x_start, self.y_rail, x_fill, self.y_rail, fill=self.color_accent, width=4, capstyle="round")

        # 4. Perilla (Knob) con efecto de brillo
        self.create_oval(x_fill-10, self.y_rail-10, x_fill+10, self.y_rail+10, fill="#FFFFFF", outline=self.color_accent, width=2)
        self.create_oval(x_fill-3, self.y_rail-3, x_fill+3, self.y_rail+3, fill=self.color_accent, outline="")

    def on_click(self, event):
        # Calcular valor basado en la posición X del ratón
        x = max(self.x_start, min(self.x_end, event.x))
        porcentaje = (x - self.x_start) / self.width_rail
        self.valor_actual = self.min_val + (porcentaje * (self.max_val - self.min_val))
        
        self.dibujar()
        
        # Ejecutar comando: envia parametro=valor/
        if self.command:
            mensaje = f"{self.parametro}={self.valor_actual:.2f}/"
            self.command(mensaje)

    def obtener_valor(self):
        return self.valor_actual