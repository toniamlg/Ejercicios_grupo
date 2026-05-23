from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

#María Antonia G
@app.get("/temperatura/{grados}", response_class=HTMLResponse)
def temperatura(request: Request, grados: int):

    if grados < 10:
        estado = "Frío"

    elif grados < 25:
        estado = "Templado"

    elif grados < 35:
        estado = "Caluroso"

    else:
        estado = "Extremo"

    return templates.TemplateResponse(
        request=request,
        name="temperatura.html",
        context={
            "grados": grados,
            "estado": estado
        }
    )

#Stefania Osorio

@app.get("/vocales/{frase}", response_class=HTMLResponse)
def vocales(request: Request, frase: str):

    letras = list(frase)

    return templates.TemplateResponse(
        request=request,
        name="vocales.html",
        context={
            "frase": frase,
            "letras": letras
        }
    )

#valentina Sierra

@app.get("/pendientes", response_class=HTMLResponse)
def pendientes(request: Request):

    tareas = [
        {"descripcion": "Hacer tarea de matemáticas", "completada": False},
        {"descripcion": "Estudiar Python", "completada": True},
        {"descripcion": "Comprar materiales", "completada": False},
        {"descripcion": "Enviar el proyecto", "completada": True}
    ]

    return templates.TemplateResponse(
        request=request,
        name="pendientes.html",
        context={
            "tareas": tareas
        }
    )