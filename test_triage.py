import unittest
from triage import prioridad, procesar


def fila(codigo, impacto="2", urgencia="3", texto="Correo"):
    return dict(id=codigo, descripcion=texto, impacto=impacto, urgencia=urgencia)


class Pruebas(unittest.TestCase):
    def test_matriz(self):
        niveles = [["Baja", "Baja", "Media"], ["Baja", "Media", "Alta"],
                   ["Media", "Alta", "Crítica"]]
        for i in range(1, 4):
            for u in range(1, 4):
                with self.subTest(i=i, u=u):
                    self.assertEqual(prioridad(i, u), (i*u, niveles[i-1][u-1]))

    def test_fuera_de_rango(self):
        for x in [0, 4, None, True, "2", 1.5]:
            with self.assertRaises(ValueError):
                prioridad(x, 1)
            with self.assertRaises(ValueError):
                prioridad(2, x)

    def test_lote(self):
        cola, cuenta, avisos = procesar([fila("T01"), fila("T02","3"),
                                        fila(" t01 ",texto="Cambio"), fila("T03","4")])
        self.assertEqual([t["id"] for t in cola], ["T02", "T01"])
        self.assertEqual(cola[1]["descripcion"], "Correo")
        self.assertEqual(cuenta, dict(aceptadas=2, duplicadas=1, invalidas=1))
        self.assertEqual(len(avisos), 2)

    def test_empate(self):
        cola, _, _ = procesar([fila("B","3","1"), fila("A","1","3")])
        self.assertEqual([t["id"] for t in cola], ["A","B"])

    def test_error_no_reserva_id(self):
        cola, cuenta, _ = procesar([fila("A",texto=" "), fila("A"), fila("B","hoy")])
        self.assertEqual(len(cola), 1)
        self.assertEqual(cuenta["invalidas"], 2)

    def test_vacio(self):
        self.assertEqual(procesar([])[0], [])
