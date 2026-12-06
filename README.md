# Sistema de Parqueadero con notificaciones por Telegram

Aplicación de escritorio en Python para administrar un parqueadero: registra la entrada y la salida de vehículos, calcula el cobro, avisa al cliente por Telegram, genera reportes de ingresos en Excel y automatiza las bitácoras del proyecto en Word.

## Funciones

- Inicio de sesión con roles (Administrador y Operario) y contraseñas cifradas.
- Registro de entrada con validación de placa y celular, y autocompletado de clientes frecuentes.
- Salida y cobro por hora o fracción, con mínimo de 1 hora.
- Gestión de clientes, tarifas y usuarios.
- Avisos de entrada y salida por Telegram (con modo simulado para desarrollar sin cuenta).
- Reportes en Excel con fórmulas y gráfico de ingresos por día.
- Bitácoras en Word y Excel de seguimiento del proyecto.

## Tecnologías

Python · CustomTkinter · SQLite · openpyxl · python-docx · Telegram Bot API

## Instalación

Requiere Python 3.10 o superior.

```
git clone https://github.com/TU_USUARIO/NOMBRE_DEL_REPOSITORIO.git
cd NOMBRE_DEL_REPOSITORIO
python -m pip install -r requirements.txt
python main.py
```

Usuarios de prueba (se crean la primera vez): `admin` / `admin123` y `operario` / `operario123`.
**Cámbialas en Configuración → Usuarios antes de usar el sistema.**

## Telegram

Sin configurar nada, el sistema trabaja en modo simulado: arma los mensajes y los guarda en la base de datos, pero no los envía.

Para activar el envío real:

1. Crea un bot con [@BotFather](https://t.me/BotFather) y copia el token.
2. Ejecuta `python main.py` una vez; se crea `services/config_telegram.json`.
3. Ábrelo y cambia `"modo"` a `"telegram"` y pega el token en `"token"`.
4. Cada cliente abre el bot, pulsa Iniciar y comparte su número.

`services/config_telegram.json` está en `.gitignore`: **no subas tu token al repositorio**.
El bot solo atiende a los clientes mientras el programa está abierto.

## Pruebas

```
python prueba_completa.py
```

Ejecuta una batería de pruebas con una base de datos temporal; no modifica tus datos.

## Estructura

```
main.py                 Ventana principal
database/               Base de datos SQLite y usuarios
screens/                Pantallas (login, entrada, salida, clientes, reportes, bitácora, configuración)
services/               Telegram, reportes en Excel y bitácoras en Word
cargar_datos_ejemplo.py Carga datos de ejemplo para ver los reportes
prueba_completa.py      Pruebas automáticas del sistema
```

## Limitaciones

- Aplicación de un solo computador, sin copias de seguridad automáticas.
- Los avisos de Telegram requieren que el cliente haya activado el bot antes.
