import customtkinter as ctk

from database import db, usuarios
from screens.bitacora import PantallaBitacora
from screens.clientes import PantallaClientes
from screens.configuracion import PantallaConfiguracion
from screens.entrada import PantallaEntrada
from screens.login import VentanaLogin
from screens.reportes import PantallaReportes
from screens.salida import PantallaSalida
from services import telegram_bot

ctk.set_appearance_mode("light")       # "light", "dark" o "system"
ctk.set_default_color_theme("blue")

PANTALLAS = {
    "Entrada": PantallaEntrada,
    "Salida": PantallaSalida,
    "Clientes": PantallaClientes,
    "Reportes": PantallaReportes,
    "Bitácora": PantallaBitacora,
    "Configuración": PantallaConfiguracion,
}
SOLO_ADMIN = {"Reportes", "Bitácora", "Configuración"}


class App(ctk.CTk):
    def __init__(self, usuario):
        super().__init__()
        self.usuario = usuario
        self.title("Sistema de Parqueadero")
        self.geometry("950x760")
        self.minsize(850, 700)

        # Barra lateral con el menú
        self.menu = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.menu.pack(side="left", fill="y")

        ctk.CTkLabel(
            self.menu, text="🚗 Parqueadero",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=(25, 5), padx=20)

        ctk.CTkLabel(
            self.menu, text=f"{usuario['nombre']}\n({usuario['rol']})",
            text_color="gray40"
        ).pack(pady=(0, 20))

        opciones = ["Entrada", "Salida", "Clientes"]
        if usuario["rol"] == "Administrador":
            opciones += ["Reportes", "Bitácora", "Configuración"]   # solo el administrador

        for texto in opciones:
            ctk.CTkButton(
                self.menu, text=texto,
                command=lambda t=texto: self.mostrar(t)
            ).pack(pady=6, padx=20, fill="x")

        ctk.CTkButton(
            self.menu, text="Cerrar sesión",
            fg_color="gray50", hover_color="gray35",
            command=self.destroy
        ).pack(side="bottom", pady=20, padx=20, fill="x")

        # Zona principal (aquí se cambia de pantalla)
        self.contenido = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.contenido.pack(side="right", fill="both", expand=True)

        self.mostrar_bienvenida()

    def _limpiar_contenido(self):
        for widget in self.contenido.winfo_children():
            widget.destroy()

    def mostrar_bienvenida(self):
        self._limpiar_contenido()
        ctk.CTkLabel(
            self.contenido, text=f"Bienvenido, {self.usuario['nombre']}",
            font=ctk.CTkFont(size=28, weight="bold")
        ).pack(pady=(40, 10))
        ctk.CTkLabel(
            self.contenido, text="Selecciona una opción del menú para comenzar."
        ).pack()
        if usuarios.clave_por_defecto(self.usuario["usuario"]):
            texto = "⚠ Estás usando la contraseña de prueba."
            if self.usuario["rol"] == "Administrador":
                texto += "\nCámbiala en Configuración → Usuarios."
            else:
                texto += "\nPídele al administrador que la cambie."
            ctk.CTkLabel(self.contenido, text=texto, text_color="#B8860B").pack(pady=20)

    def mostrar(self, seccion):
        self._limpiar_contenido()

        if seccion in SOLO_ADMIN and self.usuario["rol"] != "Administrador":
            self.mostrar_bienvenida()      # protección extra: el menú ya las oculta
            return
        if seccion == "Configuración":
            pantalla = PantallaConfiguracion(self.contenido, self.usuario)
        else:
            pantalla = PANTALLAS[seccion](self.contenido)
        pantalla.pack(fill="both", expand=True)


if __name__ == "__main__":
    db.crear_tablas()
    usuarios.crear_tabla_usuarios()
    telegram_bot.crear_tabla_notificaciones()
    telegram_bot.iniciar_escucha()     # atiende a los clientes que activan el bot

    login = VentanaLogin()
    login.mainloop()

    if login.usuario:                  # solo abre el sistema si el login fue correcto
        App(login.usuario).mainloop()
