<div align="center">

# Curso de Python

**Aprende Python desde cero con ejemplos, ejercicios y proyectos**

![Lenguaje principal](https://img.shields.io/github/languages/top/brian-emarquez/Python-Course?color=yellow)
[![Estrellas](https://img.shields.io/github/stars/brian-emarquez/Python-Course?style=flat)](https://github.com/brian-emarquez/Python-Course)
[![Forks](https://img.shields.io/github/forks/brian-emarquez/Python-Course?style=flat)](https://github.com/brian-emarquez/Python-Course/network/members)
![Último commit](https://img.shields.io/github/last-commit/brian-emarquez/Python-Course)
[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-green)](./LICENCE)

<img src="./Images/python-logo.gif" alt="Logo de Python">

</div>

Este repositorio reúne el material con el que he ido aprendiendo Python: desde variables y bucles hasta interfaces gráficas, bases de datos y automatización. Cada carpeta es un tema independiente, así que puedes seguir el orden propuesto o ir directamente a lo que necesites.

## Contenido

- [Empezar](#empezar)
- [Temario](#temario)
  - [Fundamentos](#fundamentos)
  - [Colecciones](#colecciones)
  - [Funciones y módulos](#funciones-y-módulos)
  - [Programación orientada a objetos](#programación-orientada-a-objetos)
  - [Errores, pruebas y validación](#errores-pruebas-y-validación)
  - [Archivos y bases de datos](#archivos-y-bases-de-datos)
  - [Ejercicios](#ejercicios)
- [Proyectos y automatización](#proyectos-y-automatización)
- [Tkinter](#tkinter)
- [Qt Designer](#qt-designer)
- [Temas avanzados](#temas-avanzados)
- [Guías rápidas](#guías-rápidas)
- [Otros cursos](#otros-cursos)
- [Libros recomendados](#libros-recomendados)
- [Certificados](#certificados)
- [Créditos](#créditos)
- [Apoya el proyecto](#apoya-el-proyecto)
- [Licencia](#licencia)

## Empezar

### Requisitos

- [Python 3](https://www.python.org/downloads/)
- [Git](https://git-scm.com/downloads)
- Un editor, como [Visual Studio Code](https://code.visualstudio.com/) o [PyCharm](https://www.jetbrains.com/es-es/pycharm/)

El curso está hecho en Windows. La mayoría de los ejemplos también funciona en Linux y macOS, salvo los que usan programas de Windows, como Outlook.

### Instalación

```powershell
git clone https://github.com/brian-emarquez/Python-Course.git
cd Python-Course

# Crear y activar un entorno virtual
python -m venv .venv
.venv\Scripts\activate
```

En Linux o macOS, el entorno se activa con `source .venv/bin/activate`.

### Ejecutar un ejemplo

```powershell
python "Dado/dicestimulator.py"
```

Las comillas son necesarias cuando el nombre de la carpeta tiene espacios. Los ejemplos encuentran sus imágenes, iconos y bases de datos desde cualquier carpeta. Los proyectos de Qt son la excepción: ejecútalos desde su propia carpeta.

### Librerías

Los temas básicos no necesitan instalar nada. Para el resto, instala solo lo que uses, o casi todo a la vez con `pip install -r requirements.txt` (no incluye Qt, Cufflinks ni la voz con IA):

| Para qué | Comando |
|---|---|
| Imágenes en Tkinter | `pip install pillow` |
| Calendario, HTML y PDF en Tkinter | `pip install tkcalendar tkhtmlview PyPDF2` |
| Audio y reproductor MP3 | `pip install pygame-ce mutagen` |
| Excel y análisis de datos | `pip install openpyxl pandas numpy matplotlib` |
| MySQL | `pip install mysql-connector-python` |
| MariaDB | `pip install mariadb` |
| SQL Server | `pip install pyodbc` |
| Web y APIs | `pip install requests beautifulsoup4 wikipedia` |
| Interfaces Qt | `pip install PyQt5 PySide2` ([ver nota](#qt-designer)) |
| Visión por computadora | `pip install opencv-contrib-python imutils` |
| Gráficos interactivos | `pip install plotly cufflinks` |
| Automatización | `pip install psutil schedule pywhatkit twilio pywin32` |
| Descarga de videos | `pip install yt-dlp` |

### Claves y contraseñas

Los ejemplos que usan servicios externos leen sus datos de variables de entorno, para no guardarlos en el código:

| Variable | Dónde se usa |
|---|---|
| `DB_PASSWORD` | Contraseña de MySQL, MariaDB y SQL Server |
| `AIRNOW_API_KEY` | Aplicaciones del clima ([clave gratuita](https://docs.airnowapi.org/)) |
| `WHATSAPP_NUMERO` | Número de destino en `sendWhatsApp/whatsapp.py` |
| `TWILIO_ACCOUNT_SID` y `TWILIO_AUTH_TOKEN` | Mensajes con Twilio |

```powershell
$env:DB_PASSWORD = "tu_contraseña"
```

### Revisar el código

El estilo se comprueba con [Ruff](https://docs.astral.sh/ruff/), también en cada push:

```powershell
pip install ruff
ruff check .
ruff format .
```

## Temario

### Fundamentos

| Tema | Contenido |
|---|---|
| [Python Essentials](./Python%20Essentials) | Repaso completo de lo básico: variables, bucles, listas, funciones y POO |
| [Variables](./Variables) | Declaración y uso de variables |
| [Tipos de datos](./Tipos%20de%20datos) | Números, texto y booleanos |
| Entrada por teclado: [Datos](./Datos%20por%20teclado) · [Ingreso](./Ingreso%20por%20Teclado) | Lectura de datos con `input()` |
| Salida por pantalla: [Salida](./Salida%20por%20pantalla) · [Salidas](./Salidas) | Uso de `print()` y formato |
| [Estructura general](./Estructura%20General) | Estructura de un programa en Python |
| [Condicionales](./Condicionales) | `if`, `elif` y `else` |
| [Bucles](./Bucles) | `for` y `while` |
| Cadenas: [Cadenas](./Cadenas) · [Strings](./Strings) · [Métodos](./Metodos%20de%20Cadenas) | Texto y sus métodos |

### Colecciones

| Tema | Contenido |
|---|---|
| [Listas](./Listas) | Creación, recorrido y métodos |
| [Tuplas](./Tuplas) | Colecciones inmutables |
| Conjuntos: [Conjuntos](./Conjuntos) · [Sets](./Sets) | Colecciones sin elementos repetidos |
| Diccionarios: [Diccionarios](./Diccionarios) · [Ejemplo simple](./Diccionario%20Simple) | Pares clave-valor |
| [Pilas](./Pilas) | Simulación de pilas (LIFO) |
| [Colas](./Colas) | Simulación de colas (FIFO) |

### Funciones y módulos

| Tema | Contenido |
|---|---|
| [Funciones](./Funciones) | Definición, parámetros y retorno |
| [Funciones integradas](./Funciones%20Integradas) | Funciones incluidas en Python |
| Funciones lambda: [Parte 1](./Funciones%20Lambda) · [Parte 2](./Lambda) | Funciones anónimas ([explicación](#funciones-lambda)) |
| [filter()](./Funcion%20Filter) | Filtrado de colecciones |
| [map()](./Funcion%20Map) | Transformación de colecciones |
| Decoradores: [I](./Decoradores%20I) · [II](./Decoradores%20II) | Ampliar funciones sin modificarlas |
| [Generadores](./Generadores) | Uso de `yield` |
| Módulos: [Módulos](./Modulos) · [Usabilidad](./Modulos%20Usabiidad) | Organización y reutilización de código |
| Paquetes: [Paquetes](./Paquetes) · [Distribuibles](./Paquetes_Distribuibles) | Creación y distribución de paquetes |

#### Funciones lambda

Una función lambda es una función pequeña y anónima. Se escribe en una sola línea, acepta cualquier número de argumentos y contiene una única expresión, cuyo resultado devuelve.

```python
# Función normal
def suma(x, y):
    return x + y


# La misma función como lambda
suma_lambda = lambda x, y: x + y

print(suma_lambda(2, 3))  # 5
```

Su uso más habitual es pasarla como argumento a otra función:

```python
numeros = [1, 2, 3, 4]

pares = list(filter(lambda n: n % 2 == 0, numeros))  # [2, 4]
dobles = list(map(lambda n: n * 2, numeros))  # [2, 4, 6, 8]
```

También sirve para transformar una columna de pandas sin escribir un bucle:

```python
import pandas as pd

df = pd.DataFrame({"precio": [10, 20, 30]})
df["con_igv"] = df["precio"].apply(lambda p: p * 1.18)
```

### Programación orientada a objetos

La programación orientada a objetos (POO) organiza el código en objetos que agrupan datos (atributos) y comportamiento (métodos). Sus cuatro pilares son:

- **Abstracción:** mostrar solo lo esencial de un objeto.
- **Encapsulación:** proteger los datos internos.
- **Herencia:** crear clases a partir de otras.
- **Polimorfismo:** usar un mismo método con comportamientos distintos.

Un buen diseño busca además alta **cohesión** (cada clase hace una sola cosa) y bajo **acoplamiento** (las clases dependen poco unas de otras).

<img src="./Images/poo.png" alt="Conceptos de la programación orientada a objetos">

| Tema | Contenido |
|---|---|
| POO: [I](./POO) · [II](./POO%202) | Clases, objetos, atributos y métodos |
| Herencia: [I](./POO%202%20-%20Herencia) · [II](./POO2%20-%20Herencia) | Reutilización de clases |
| [Polimorfismo](./POO%202%20-%20Polimorfismo) | Un mismo método con distintos comportamientos |

### Errores, pruebas y validación

| Tema | Contenido |
|---|---|
| Errores y excepciones: [Errores](./Errores%20y%20Excepciones) · [Excepciones](./Excepciones) | `try`, `except`, `finally` y `raise` |
| Documentación y pruebas: [I](./Documentacion%20y%20Pruebas) · [II](./Documentacion%20y%20Pruebas%20II) · [III](./Documentacion%20y%20Pruebas%20III) | Docstrings y `doctest` |
| Expresiones regulares: [I](./Expresiones%20Regulares%20I) · [II](./Expresiones%20Regulares%20II) · [III](./Expresiones%20ReguLares%20III) · [IV](./Expresiones%20Regulares%20IV) | Búsqueda de patrones con `re` |
| Validación de correos: [Básica](./Email) · [ValidacionEmail](./ValidacionEmail) | Comprobación de direcciones de email |

### Archivos y bases de datos

| Tema | Contenido |
|---|---|
| Archivos externos: [I](./Archivos%20Externos%20I) · [II](./Archivos%20Externos%20II) | Lectura y escritura de archivos |
| Serialización: [I](./Serializacion) · [II](./Serializacion%20II) | Guardar objetos con `pickle` |
| [Guardado permanente](./Guardado%20Permanenete) | Persistencia de objetos en disco |
| [JSON](./Json) | Extracción de datos en formato JSON |
| [Importar Excel](./ImportarExcel) | Notas para leer Excel con pandas |
| Bases de datos: [I](./BBDD%20I) · [II](./BBDD%20II) · [III](./BBDD%20III) · [IV](./BBDD%20IV) | SQLite y MariaDB desde Python |
| [CRUD por consola](./Crud%20Console) | Crear, leer, actualizar y borrar con SQLite |
| SQL Server: [Conexión](./Connect-DB) · [Pruebas](./Test%20SQLServer) | Conexión con `pyodbc` |

### Ejercicios

| Tema | Contenido |
|---|---|
| [Ejercicios básicos](./Ejercicios%20Basicos) | Primeros problemas resueltos |
| [Ejercicios de condicionales](./Ejercicios%20Condicionales) | Práctica con `if` |
| [Ejercicios de bucles](./Ejercicios%20Bucles) | Práctica con `for` y `while` |
| [Ejercicios de colecciones](./Ejercicios%20Colecciones) | Práctica con listas, tuplas y diccionarios |
| Práctica guiada: [I](./Practica%20Guiada%20I) · [II](./Practica%20Guiada%20II) · [III](./Practica%20Guiada%20III) · [IV](./Practica%20Guiada%20IV) · [V](./Practica%20Guiada%20V) · [VI](./Practica%20Guiada%20VI) | Ejercicio desarrollado paso a paso |

## Proyectos y automatización

| Tema | Contenido |
|---|---|
| [Descargador de videos](./download-files) | Descarga videos con `yt-dlp` (usa FFmpeg para la máxima calidad) |
| [Descarga de adjuntos de Outlook](./DownloadMail) | Guarda adjuntos del correo con `pywin32` |
| [Mensajes de WhatsApp](./sendWhatsApp) | Envío programado con `pywhatkit` y Twilio |
| [Renombrar archivos](./rename) | Renombra reportes según la fecha |
| [Copiar archivos](./Copy) | Automatiza la copia de archivos |
| Espacio en disco: [Script](./Disk_usage) · [Eligiendo el disco](./tamanoDisco) | Muestra el espacio total, usado y libre con `psutil` |
| [Generar ejecutables](./Generacion%20Ejecutables) | Crear un `.exe` con PyInstaller |
| [Diccionario](./Proyect%20Dictionary) | Buscador de palabras |
| [Ahorcado](./Proyect%20Game%20hangmen) | Juego clásico de adivinar palabras |
| [Dado](./Dado) | Simulador de un dado en consola |
| [Egg Catcher](./Egg%20Catcher) | Juego de atrapar huevos con Tkinter |
| [Caterpillar](./Caterpillar) | Juego de la oruga con `turtle` |
| [Robot](./Robot) | Dibujo de un robot con `turtle` |
| [Mascota de pantalla](./Screenpet) | Mascota animada con Tkinter |
| [Árbol de Navidad](./Christmas%20tree) | Árbol dibujado con Python |

## Tkinter

Tkinter es la librería estándar de Python para crear interfaces gráficas. Viene incluida en el instalador de Windows; para comprobar que funciona, ejecuta `python -m tkinter` y debería abrirse una ventana de prueba.

<img src="./Images/Tkinter-Grid2.jpg" alt="Cuadrícula de Tkinter">

Toda aplicación sigue los mismos pasos: importar el módulo, crear la ventana, añadir los widgets e iniciar el bucle de eventos.

```python
import tkinter as tk

ventana = tk.Tk()
ventana.title("Aplicación de muestra")

tk.Label(ventana, text="¡Hola, mundo!").pack(padx=20, pady=10)
tk.Button(ventana, text="Salir", command=ventana.destroy).pack(pady=10)

ventana.mainloop()
```

Haz clic en cada categoría para ver sus ejemplos:

<details>
<summary><b>Primeros pasos</b></summary>

- Interfaz gráfica paso a paso: [I](./interfas%20Grafica%20I%20%28GUI%29) · [II](./Interfas%20Grafica%20II%20%28Gui%29) · [III](./Interfas%20Grafica%20III%20%28GUI%29) · [IV](./Interfas%20Grafica%20IV%20%28GUI%29) · [V](./Interfas%20Grafica%20V%20%28GUI%29) · [VI](./Interfas%20Grafica%20VI%20%28GUI%29) · [VII](./Interfas%20Grafica%20VII%20%28GUI%29) · [VIII](./Interfas%20Grafica%20VIII%20%28GUI%29) · [IX](./Interfas%20Grafica%20IX%20%28GUI%29) · [X](./Interfas%20Grafica%20X%20%28GUI%29) · [XI](./Interfas%20Grafica%20XI%20%28GUI%29) · [XII](./Interfas%20Grafica%20XII%20%28GUI%29) · [XIII](./Interfas%20Grafica%20XIII%20%28GUI%29)
- [Posicionamiento](./Python%20Tkinter%20Positioning)
- [Botones](./Python%20Tkinter%20Creating%20Buttons)
- Campos de entrada: [I](./Python%20Tkinter%20Creating%20Input%20fields) · [II](./Python%20Tkinter%20Creating%20Input%20fields%20II)
- [Varios campos de entrada automáticos](./Python%20Tkinter%20Creating%20Multiple%20Entry%20Boxes%20Automatically)
- [Clases](./Python%20Tkinter%20Classes)
- [Frames](./Python%20Tkinter%20Adding%20Frames)
- [Iconos e imágenes](./Python%20Tkinter%20Using%20Icons%2C%20Image)
- Actualizar widgets con `config()`: [I](./Python%20TKinter%20Using%20config%28%29%20to%20update%20widget) · [II](./Python%20Tkinter%20Using%20Config%28%29%20to%20update)
- [No usar `pack` en la misma línea](./Python%20Tkinter%20Dont%20Packon%20the%20same%20Line)
- [Hilos (threading)](./Python%20Tkinter%20Threading)
- [Crear un ejecutable `.exe`](./Python%20Tkinter%20Standalone%20EXE%20Executable)

</details>

<details>
<summary><b>Widgets</b></summary>

- [Casillas de verificación](./Python%20Tkinter%20Checkboxes)
- [Botones de opción](./Python%20Tkinter%20Radio%20Butttons)
- [Botones con imagen y redondeados](./Python%20Tkinter%20Image%20Buttons%20and%20Rounded%20Buttons)
- [Botones con bitmaps](./Python%20TKinter%20Button%20Bitmaps)
- [Interruptor encendido/apagado](./Python%20Tkinter%20On-Off%20Button%20Switch)
- [Deslizadores](./Python%20Tkinter%20Sliders)
- Spinbox: [Uso](./Python%20Tkinter%20Spinboxes) · [Reiniciar](./Python%20Tkinter%20How%20to%20Reset%20a%20Spinbox%20with%20Tkinter)
- [Barras de progreso](./Python%20Tkinter%20Progress%20Bars)
- [Barra de estado](./Python%20Tkinter%20Adding%20a%20Status%20Bar)
- Listas (Listbox): [Uso](./Python%20Tkinter%20List%20Boxes) · [Scrollbar](./Python%20Tkinter%20Add%20Scrollbars%20to%20List%20Boxes)
- Menús desplegables: [Uso](./Python%20Tkinter%20Dropdown%20Menus) · [Combo Boxes](./Python%20Tkinter%20Binding%20Dropdown%20Menus%20and%20Combo%20Boxes) · [Dependientes](./Python%20Tkinter%20Dependent%20Drop%20Downs%20and%20List%20Boxes)
- Barras de menú: [Uso](./Python%20Tkinter%20Menu%20Bars) · [Con frames](./Python%20Tkinter%20Using%20Frames%20with%20Menus) · [Desactivar o borrar opciones](./Python%20tkinter%20How%20to%20Disable%20or%20Delete%20a%20Menu%20item)
- [Menú con clic derecho](./Python%20Tkinter%20Right%20Click%20Menu%20Popups)
- [Pestañas](./Python%20Tkinter%20Create%20Tab%20in%20Your%20GUI)
- [Paneles divididos](./Python%20Tkinter%20Paned%20Windows)
- [Selector de color](./Python%20Tkinter%20Color%20Picker)
- [Calendario](./Python%20Tkinter%20Create%20a%20Data%20Picker%20Calendar)
- Textos de ayuda (tooltips): [Balloon](./Python%20Tkinter%20Ballon%20Text%20Tools) · [Hover](./Python%20Tkinter%20Button%20Mouse%20on-Hover%20Popup%20Message)
- Treeview: [I](./Python%20Tkinter%20Treeview) · [II Añadir y quitar](./Python%20Tkinter%20Treeview%20II%20add%20Remove%20Records) · [III Color y estilo](./Python%20Tkinter%20Treeview%20III%20Color%20and%20Style) · [IV Filas alternas](./Python%20Tkinter%20Treeview%20IV%20Striped%20Rows) · [V Scrollbar](./Python%20Tkinter%20Treeview%20V%20Scrollbar) · [VI Actualizar](./Python%20Tkinter%20Treeview%20VI%20update%20records) · [VII Mover filas](./Python%20Tkinter%20Treeview%20VII%20Binding%20and%20Moving%20Rows)

</details>

<details>
<summary><b>Texto y formularios</b></summary>

- [Cuadro de texto](./Python%20Tkinter%20Text-Box)
- [Negrita y cursiva](./Python%20Tkinter%20Text%20Bold%20and%20Italics%20Text)
- [Deshacer y rehacer](./Python%20Tkinter%20Undo%20and%20Redo%20Text%20Button)
- [Imágenes en un cuadro de texto](./Python%20Tkinter%20%20Add%20Images%20to%20Text%20Box)
- [Leer y escribir archivos de texto](./Python%20Tkinter%20Read%20and%20Write%20to%20Text%20Files)
- [Fuentes personalizadas](./Python%20Tkinter%20How%20To%20Define%20Custom%20Fonts)
- [Caracteres Unicode y especiales](./Python%20Tkinter%20Unicode%20Character%20%26%20Special%20Characters)
- [Widget Message para bloques de texto](./Python%20Tkinter%20How%20To%20Use%20The%20Message%20Widget%20For%20Blocks%20of%20Text)
- [Posición del texto en etiquetas](./Python%20Tkinter%20How%20To%20Position%20Label%20Text)
- Etiquetas en la cuadrícula: [Sobrescribir](./Python%20Tkinter%20Overwrite%20Grid%20Labels) · [Eliminar](./Python%20Tkinter%20Remove%20Labels)
- [Copiar texto de una etiqueta](./Python%20Tkinter%20Secret%20Label%20Copying%20Hach)
- [Altura de un campo de entrada](./Python%20Tkinter%20How%20To%20Risize%20Entry%20Box%20height)
- [Validar números enteros](./Python%20Tkinter%20How%20Validate%20an%20Entry%20Widget%20Integer)
- [Orden de tabulación y foco](./Python%20Tkinter%20How%20To%20ser%20Tab%20Order%20and%20Focus)
- [Búsqueda y autocompletado](./Python%20Tkinter%20Basic%20Search%20and%20Autofill)
- [HTML en Tkinter](./Python%20Tkinter%20How%20To%20Use%20HTML%20In%20Your%20Tkinter%20App)

</details>

<details>
<summary><b>Ventanas y diseño</b></summary>

- [Crear ventanas nuevas](./Python%20Tkinter%20Create%20New%20Windows)
- [Centrar la ventana](./Python%20Tkinter%20How%20to%20Center%20Windows%20on%20the%20Screen)
- [Obtener alto y ancho](./Pyhton%20Tkinter%20Get%20Height%20and%20Width)
- Redimensionar la ventana: [Dinámicamente](./Python%20Tkinter%20How%20to%20Resize%20a%20Window%20Dynamically) · [Sizegrip](./Python%20Tkinter%20How%20To%20Resize%20Your%20App%20With%20The%20Sizegrip%20Widget) · [Panel de control](./Python%20Tkinter%20Window%20Resizer%20Control%20Panel)
- Botones adaptables: [Tamaño](./Python%20Tkinter%20Dybamically%20Resize%20Buttons%20when%20Resizing%20a%20Window) · [Texto](./Python%20Tkinter%20How%20To%20Dynamically%20Resize%20Button%20Text)
- Imágenes de fondo: [Uso](./Python%20Tkinter%20How%20To%20Use%20Images%20as%20Backgrounds) · [Adaptables](./Python%20Tkinter%20Dynamically%20Resize%20Background%20Images)
- [Scrollbar en pantalla completa](./Python%20Tkinter%20Adding%20Full%20Screen%20ScrollBar)
- [Ventanas transparentes](./Python%20Tkinter%20Transparent%20Windows)
- [Pantalla de inicio (splash)](./Python%20Tkinter%20how%20To%20Create%20a%20Splash%20Screen)
- [Margen en un solo lado](./Python%20Tkinter%20one%20SIded%20Widget%20Padding)
- [Borrar los widgets de un frame](./Python%20Tkinter%20Delete%20Frame%20Children%20Widgets)
- [Opciones ocultas de un widget](./Python%20Tkinter%20How%20to%20Unlock%20the%20Hidden%20Keys%20of%20f%20a%20Widget)
- Cuadros de mensaje: [Uso](./Python%20Tkinter%20Message%20Boxes) · [Personalizados](./Python%20Tkinter%20Custom%20Message%20Box%20Popups)
- [Abrir archivos con un diálogo](./Python%20Tkinter%20Open%20Files%20Dialog%20Box)

</details>

<details>
<summary><b>Canvas, imágenes, eventos y sonido</b></summary>

- [Dibujar líneas y formas](./Python%20Tkinter%20How%20Draw%20Lines%20and%20Shapes%20with%20Canvas)
- [Mover figuras con el teclado](./Python%20Tkinter%20Move%20Canvas%20shapes%20with%20Arrow%20Keys)
- [Mover imágenes](./Python%20Tkinter%20how%20to%20Move%20Images%20on%20Canvas)
- Arrastrar imágenes con el ratón: [I](./Python%20Tkinter%20Drag%20and%20Drop%20Images%20With%20the%20Mouse) · [II](./Python%20Tkinter%20Drag%20and%20Drop%20Images%20The%20Mouse)
- [Campos de entrada en un canvas](./Python%20TKinter%20Using%20Entry%20Boxes%20On%20Canvas)
- [Redimensionar imágenes](./Python%20Tkinter%20How%20to%20Resize%20Images)
- [Animar widgets](./Python%20Tkinter%20How%20To%20Animate%20Widgets)
- [Animación al pasar el ratón](./Python%20Tkinter%20Mouse%20On%20Hover%20Image%20Animation)
- [Cambiar el cursor](./Python%20TKinter%20Changing%20The%20Mouse%20Cursor)
- [Eventos de teclado](./Python%20Tkinter%20Keyboard%20Event%20Binding)
- Sonido: [Campana del sistema](./Python%20TKinter%20How%20To%20Ring%20The%20System%20Bell) · [Música](./Python%20Tkinter%20Sounds%20and%20Music)
- [Gráficos con Matplotlib](./Python%20Tkinter%20Matplolib%20Charts)

</details>

<details>
<summary><b>Bases de datos, CRM y archivos</b></summary>

- Base de datos SQLite: [Uso](./Python%20Tkinter%20Using%20Databases) · [Construcción](./Python%20Tkinter%20Building%20out%20Database) · [Eliminar registros](./Python%20Tkinter%20Delete%20a%20Record) · [Actualizar I](./Python%20Tkinter%20Update%20a%20Record) · [Actualizar II](./Python%20Tkinter%20Update%20a%20Record%20II)
- CRM con MySQL/MariaDB: [Conexión](./Python%20Tkinter%20MariaDB) · [Herramienta](./Python%20Tkinter%20Create%20CRM%20database%20Tool) · [Base y tabla](./Python%20Tkinter%20Create%20a%20Database%20and%20Table%20CRM) · [Campos](./Python%20Tkinter%20Add%20Input%20Boxes%20For%20Our%20CRM%20Tool) · [Listar clientes](./Python%20Tkinter%20Lookup%20all%20CustomersCRM) · [Buscar por apellido](./Python%20Tkinter%20Lookup%20Customer%20By%20Last%20Name%20CRM) · [Varios resultados](./Python%20Tkinter%20Multiple%20CRM%20search%20Results) · [Búsqueda con desplegable](./Python%20Tkinter%20Drop%20Box%20Database%20Search%20CRM) · [Actualizar](./Python%20Tkinter%20Update%20MariaDb%20records) · [Exportar a Excel](./Python%20Tkinter%20Export%20CRM%20Database%20to%20Excel%20File) · [Treeview](./Python%20Tkinter%20Add%20Functionality%20To%20Treeview%20CRM%20App)
- Excel: [Uso](./Python%20Tkinter%20Using%20Excel%20Spreadsheets) · [Abrir](./Python%20Tkinter%20Open%20Excell%20Spreadsheet) · [Columnas a Listbox](./Python%20Tkinter%20How%20To%20add%20Excel%20Spreadsheet%20columns%20to%20listbox)
- [Leer un PDF](./Python%20Tkinter%20How%20To%20Read%20A%20PDF%20File)
- [Guardar en `.dat` en lugar de una base de datos](./Python%20Tkinter%20Save%20To%20Dat%20File%20Instead%20of%20Databases)

</details>

<details>
<summary><b>Aplicaciones completas</b></summary>

- Editor de texto: [I](./Python%20Tkinter%20Build%20A%20text%20Editor) · [II](./Python%20Tkinter%20Build%20A%20text%20Editor%20II) · [III](./Python%20Tkinter%20Build%20A%20text%20Editor%20III) · [IV](./Python%20Tkinter%20Build%20A%20text%20Editor%20IV) · [V](./Python%20Tkinter%20Build%20A%20text%20Editor%20V) · [VI](./Python%20Tkinter%20Build%20A%20text%20Editor%20VI) · [VII](./Python%20Tkinter%20Build%20A%20text%20Editor%20VII) · [VIII](./Python%20Tkinter%20Build%20A%20text%20Editor%20VIII) · [IX](./Python%20Tkinter%20Build%20A%20text%20Editor%20VIX) · [X](./Python%20Tkinter%20Build%20A%20text%20Editor%20X)
- Lista de tareas: [I](./Python%20Tkinter%20All%20List%20I) · [II Marcar](./Python%20Tkinter%20All%20List%20II%20Cross%20and%20Uncross%20From%20ToDo%20List) · [III Guardar y abrir](./Python%20Tkinter%20All%20List%20III%20Save%20and%20Open%20ToDo%20Lists)
- Tarjetas de geografía: [Inicio](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20APP) · [I](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20I) · [II](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20II) · [III](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20III) · [IV](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20IV) · [V](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20V) · [VI](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20VI) · [VII](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20VII) · [VIII](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20VIIi) · [IX](./Python%20Tkinter%20Build%20a%20Geography%20Flashcard%20IX)
- [Tarjetas de idiomas](./Python%20Tkinter%20Build%20A%20Foreign%20Language%20Flashcard%20App)
- [Reproductor MP3](./Python%20TKinter%20Build%20An%20MP3%20Player)
- [Paint](./Python%20Tkinter%20Build%20a%20Paint%20APP)
- [Visor de imágenes](./Python%20Tkinter%20Build%20an%20Imagen%20Viewer)
- Clima: [App](./Python%20Tkinter%20Build%20a%20Weather%20App) · [Colores](./Python%20Tkinter%20Change%20Colors%20Weather%20App) · [Código postal](./Pyhton%20Tkinter%20Add%20ZipCode)
- [Precio de Bitcoin con BeautifulSoup](./Python%20Tkinter%20Bitcoin%20Price%20Web%20Scraper%20With%20BeautifulSoup)
- [Conversor de monedas](./Python%20Tkinter%20Build%20A%20Currency%20Converter%20App)
- [Buscador de Wikipedia](./Python%20Tkinter%20Build%20A%20Wikipedia%20Search%20App)
- [Generador de contraseñas](./Python%20Tkinter%20Build%20A%20Strong%20Password%20Generator%20App)
- Relojes y temporizadores: [Reloj](./Python%20Tkinter%20Timers%20and%20Clocks) · [Cuenta atrás](./Python%20Tkinter%20Dates%20and%202020%20Countdown%20App)
- [Sorteo aleatorio](./Python%20Tkinter%20Random%20Winner%20Generador)
- Abrir otros programas: [Externos](./Python%20Tkinter%20How%20to%20Open%20External%20Programns) · [De Python](./Python%20Tkinter%20Using%20Other%20Python%20Programs%20in%20you%20App)

</details>

<details>
<summary><b>Juegos</b></summary>

- [Tres en raya](./Python%20Tkinter%20Tic%20Tac%20Toe%20Game)
- [Piedra, papel o tijera](./Python%20Tkinter%20Rock%20Paper%20Scissors%20Game)
- Parejas: [I](./Python%20Tkinter%20Tile%20Matching%20Game) · [II](./Python%20Tkinter%20Tile%20Matching%20Game%20II)
- Palabras desordenadas: [I](./Python%20Tkinter%20Word%20Jumble%20Game) · [II](./Python%20Tkinter%20Word%20Jumble%20Game%20II)
- [Adivina el número](./Python%20Tkinter%20Color%20Changing%20Number%20Guessing%20Game)

</details>

## Qt Designer

Qt Designer permite diseñar interfaces gráficas arrastrando y soltando componentes, y convertir después el diseño en código Python.

<img src="./Images/QtDesigner.png" alt="Ventana de Qt Designer">

| Proyecto | Contenido |
|---|---|
| [QT-Formulario](./QT-Formulario) | Formulario básico |
| [QT-PySide](./QT-PySide) | Interfaz moderna con PySide2 |
| [QT-RegisterUI](./QT-RegisterUI) | Pantalla de registro |
| [QT-RenderTimeCalculator](./QT-RenderTimeCalculator) | Calculadora de tiempo de renderizado |
| [QT-Toggle Menu](./QT-Toogle%20Menu) | Menú lateral desplegable |

> [!NOTE]
> Estos proyectos usan PySide2 y PyQt5. PySide2 ya no recibe versiones nuevas y no se instala en Python 3.11 o posterior: para ejecutarlos necesitas Python 3.10 o anterior. Para proyectos nuevos, usa [PySide6](https://pypi.org/project/PySide6/).

Convertir los archivos de Qt Designer en código Python:

| Acción | PySide2 | PyQt5 |
|---|---|---|
| Interfaz (`.ui`) | `pyside2-uic ventana.ui -o ventana.py` | `pyuic5 -x ventana.ui -o ventana.py` |
| Recursos (`.qrc`) | `pyside2-rcc recursos.qrc -o recursos_rc.py` | `pyrcc5 recursos.qrc -o recursos_rc.py` |

## Temas avanzados

| Tema | Contenido |
|---|---|
| [Voz con IA](./AI-Voice) | Generación de voz con `tortoise-tts` |
| Reconocimiento facial: [OpenCV](./Reconocimiento%20Facial) · [EasyRecognition](./EasyRecognition) | Detección de rostros con OpenCV |
| [Gráficos interactivos](./Plotly%20and%20cufflinks) | Plotly y Cufflinks |
| [Gráficos geográficos](./Geographical%20plottings) | Mapas con Plotly |
| [Mapa del Perú](./Geographic%20Map%20of%20Peru) | Tarjetas para aprender la geografía del Perú |
| [Keylogger](./Keylogger) | Registro de teclas con `pynput`. Solo con fines educativos y en equipos propios |

## Guías rápidas

<details>
<summary><b>Comandos de Python y pip</b></summary>

| Acción | Comando |
|---|---|
| Ver la versión de Python | `python --version` |
| Actualizar pip | `python -m pip install --upgrade pip` |
| Ver los paquetes instalados | `pip list` |
| Ver los paquetes desactualizados | `pip list --outdated` |
| Actualizar un paquete | `pip install --upgrade nombre` |
| Desinstalar un paquete | `pip uninstall nombre` |
| Guardar las dependencias | `pip freeze > requirements.txt` |
| Instalar las dependencias | `pip install -r requirements.txt` |

</details>

<details>
<summary><b>Crear un ejecutable (.exe)</b></summary>

```powershell
pip install pyinstaller

# Aplicación con ventana, sin consola
pyinstaller --windowed archivo.py

# Todo en un solo archivo
pyinstaller --windowed --onefile archivo.py
```

El resultado se guarda en la carpeta `dist`.

</details>

<details>
<summary><b>Crear archivos y carpetas en PowerShell</b></summary>

```powershell
ni archivo.py    # Crear un archivo
md carpeta       # Crear una carpeta
```

</details>

<details>
<summary><b>Jupyter Notebook</b></summary>

<img src="./Images/jupyter.png" alt="Jupyter Notebook">

```powershell
pip install notebook              # Instalar
jupyter notebook                  # Ejecutar
pip install --upgrade notebook    # Actualizar
```

El tema oscuro viene incluido: menú **Settings > Theme**.

</details>

<details>
<summary><b>Anaconda</b></summary>

[Anaconda](https://www.anaconda.com/) es una distribución de Python y R orientada a la ciencia de datos y el aprendizaje automático. Incluye las librerías más usadas y facilita la gestión de entornos y paquetes.

<img src="./Images/anaconda.png" alt="Anaconda Navigator">

</details>

<details>
<summary><b>Buenas prácticas en los commits de Git</b></summary>

Un mensaje de commit tiene un título y, si hace falta, un cuerpo y un pie, separados por líneas en blanco:

```text
tipo: resumen en unos 50 caracteres

Explica qué cambia y por qué, no cómo (eso ya lo muestra el código).

Resolves: #123
```

| Tipo | Uso |
|---|---|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de un error |
| `docs` | Cambios en la documentación |
| `style` | Formato, sin cambios en la lógica |
| `refactor` | Reorganización del código |
| `test` | Pruebas |
| `chore` | Mantenimiento |

Más información: [guía de estilo de Udacity](https://udacity.github.io/git-styleguide/) · [Notas sobre commits](./GIT)

Para actualizar Git en Windows: `git update-git-for-windows`

</details>

## Otros cursos

| Curso | Descripción |
|---|---|
| [Inteligencia artificial](https://github.com/brian-emarquez/Artificial-intelligence) | NumPy, PyTorch, álgebra lineal, cálculo y redes neuronales |
| [Python Django](https://github.com/brian-emarquez/Python-Django) | Desarrollo web con el framework [Django](https://www.djangoproject.com/) |
| [Python Kivy](https://github.com/brian-emarquez/Python-Kivy) | Aplicaciones móviles y multitáctiles con [Kivy](https://kivy.org/) |

## Libros recomendados

| Libro | Autor | Editorial |
|---|---|---|
| [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) (se puede leer gratis en línea) | Al Sweigart | No Starch Press |
| [Python Crash Course](https://nostarch.com/python-crash-course-3rd-edition) | Eric Matthes | No Starch Press |

## Certificados

Certificación de Python (básico) e insignia de 5 estrellas en HackerRank:

<a href="./Skills%20Certification/PythonBasic.png"><img src="./Skills%20Certification/Badges/python_basic_skill.png" alt="Certificado de Python básico de HackerRank"></a>
<img src="./Skills%20Certification/Badges/python_5_star.png" alt="Insignia de 5 estrellas en Python de HackerRank">

## Créditos

Parte del material está basado en los cursos de:

- [Píldoras Informáticas](https://www.pildorasinformaticas.es/)
- [Codemy](https://codemy.com/)
- Itoo.dev

## Apoya el proyecto

Si el curso te resulta útil, deja una estrella ⭐ en el repositorio o [invítame un café por PayPal](https://www.paypal.com/donate?hosted_button_id=98U3T62494H9Y) ☕

## Licencia

Distribuido bajo la licencia MIT. Consulta el archivo [LICENCE](./LICENCE).
