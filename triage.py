"""Triage local. Cada ejecución procesa un único lote de solicitudes."""
import csv
from collections import Counter
from pathlib import Path

CARPETA = Path(__file__).resolve().parent


def prioridad(impacto, urgencia):
    """Recibe dos enteros de 1 a 3. Devuelve puntaje y categoría."""


    if type(impacto) is not int or impacto not in {1, 2, 3}:
        raise ValueError("Error. El impacto se mide con un entero entre 1 y 3.")

    if type(urgencia) is not int or urgencia not in {1, 2, 3}:
        raise ValueError("Error. La urgencia se mide con un entero entre 1 y 3.")


    puntaje = impacto * urgencia 

    if puntaje in {1, 2}:
        categoria = "Baja"
    elif puntaje in {3,4}:
        categoria = "Media"
    elif puntaje == 6:
        categoria = "Alta"

    else:
        categoria = "Crítica"

    return puntaje, categoria


def procesar(filas):
    """Devuelve una lista de tickets, un Counter y una lista de avisos."""

    cola = []
    conteo = Counter(aceptadas=0, duplicadas=0, invalidas=0)
    id_vistos = set()
    avisos = []

    for numero, fila in enumerate(filas, start=2):

        if None in fila:
            conteo["invalidas"] += 1
            avisos.append(f"Fila {numero}: columnas adicionales.")
            continue

        codigo = (fila.get("id") or "").strip().upper()
        descripcion = (fila.get("descripcion") or "").strip()
        impacto = (fila.get("impacto") or "").strip()
        urgencia = (fila.get("urgencia") or "").strip()

        if not codigo or not descripcion:
            conteo["invalidas"] += 1
            avisos.append(f"Fila {numero}: faltan datos obligatorios.")
            continue

        if impacto not in {"1", "2", "3"} or urgencia not in {"1", "2" ,"3"}:
            conteo["invalidas"] += 1
            avisos.append(f"Fila {numero}: impacto o urgencia inválidos.")
            continue

        puntaje, categoria = prioridad(int(impacto), int(urgencia))

        ticket = {
            "id": codigo,
            "descripcion": descripcion,
            "puntaje": puntaje,
            "prioridad": categoria

        }
        if codigo in id_vistos:
            conteo["duplicadas"] += 1
            avisos.append(f"Fila {numero}: ticket {codigo} duplicado.")
            continue
        
        id_vistos.add(codigo)
        
        cola.append(ticket)
        conteo["aceptadas"] += 1

    cola.sort(key=lambda ticket: (-ticket["puntaje"], ticket["id"]))
    return cola, conteo, avisos





def main():
    with (CARPETA / "sample.csv").open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo, strict=True)
        if lector.fieldnames != ["id", "descripcion", "impacto", "urgencia"]:
            raise ValueError("Revisá la cabecera del archivo")
        cola, conteo, avisos = procesar(lector)

    lineas = ["TRIAGE | Cola de atención"]
    for ticket in cola:
        lineas.append("{id} | {prioridad} ({puntaje}) | {descripcion}".format(**ticket))
    if not cola:
        lineas.append("Sin tickets válidos")
    lineas.extend(["", f"Aceptadas: {conteo['aceptadas']} | "
                   f"Duplicadas: {conteo['duplicadas']} | Inválidas: {conteo['invalidas']}"])
    lineas.extend(avisos)
    informe = "\n".join(lineas)
    (CARPETA / "informe.txt").write_text(informe + "\n", encoding="utf-8")
    print(informe)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"No se generó un informe nuevo. {error}")
