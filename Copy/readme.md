# Copiar archivos

> [!WARNING]
> `main.py` mueve los archivos de `C:\DB\Backups` a la carpeta de destino y después **borra todo lo que quede en la carpeta de origen**, incluidas sus subcarpetas, que no se copian. Revisa las rutas antes de ejecutarlo.

Crear el ejecutable:

```powershell
pip install pyinstaller
pyinstaller --onefile --icon=copy.ico main.py
```
