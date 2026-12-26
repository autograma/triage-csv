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

    #lista vacía para cola
    cola = []
    #Counter para conteo
    Counter()

    id_vistos = ()
    enumerate(filas, start=2)
    return 
    

    # TODO 3. Recorré las filas, validá y detectá IDs repetidos.
    # TODO 4. Ordená la cola y devolvé los tres resultados.
    raise NotImplementedError("Completá procesar()")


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
