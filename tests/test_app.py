"""Pruebas de la API REST usando el cliente de pruebas de Flask.

Usan una base de datos temporal, así nunca tocan datos/gestor_notas.db.
"""

import os
import sqlite3
import tempfile
import unittest

# La ruta de la base se define ANTES de importar la app,
# porque database.py la lee al importarse.
_TEMP = tempfile.TemporaryDirectory()
os.environ["GESTOR_DB_PATH"] = os.path.join(_TEMP.name, "pruebas.db")

from app import app  # noqa: E402
import database  # noqa: E402


class PruebasApi(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.cliente = app.test_client()
        with sqlite3.connect(database.RUTA_DB) as conexion:
            conexion.execute("DELETE FROM estudiantes")

    def crear(self, nombre="Ana Gómez", notas=(4.5, 3.8, 4.2)):
        return self.cliente.post(
            "/api/estudiantes", json={"nombre": nombre, "notas": list(notas)}
        )

    def test_health_responde_ok(self):
        respuesta = self.cliente.get("/api/health")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.get_json()["estado"], "ok")

    def test_pagina_principal_carga(self):
        respuesta = self.cliente.get("/")
        self.assertEqual(respuesta.status_code, 200)
        respuesta.close()

    def test_crear_estudiante(self):
        respuesta = self.crear()
        self.assertEqual(respuesta.status_code, 201)
        datos = respuesta.get_json()
        self.assertEqual(datos["promedio"], 4.17)
        self.assertEqual(datos["estado"], "Aprobado")

    def test_rechaza_nota_fuera_de_rango(self):
        respuesta = self.crear(notas=(4.0, 6.0, 3.0))
        self.assertEqual(respuesta.status_code, 400)

    def test_rechaza_nombre_vacio(self):
        respuesta = self.crear(nombre="   ")
        self.assertEqual(respuesta.status_code, 400)

    def test_listar_actualizar_y_eliminar(self):
        estudiante_id = self.crear().get_json()["id"]
        self.assertEqual(len(self.cliente.get("/api/estudiantes").get_json()), 1)

        actualizado = self.cliente.put(
            f"/api/estudiantes/{estudiante_id}",
            json={"nombre": "Ana Gómez", "notas": [2.0, 2.5, 2.0]},
        )
        self.assertEqual(actualizado.get_json()["estado"], "Reprobado")

        borrado = self.cliente.delete(f"/api/estudiantes/{estudiante_id}")
        self.assertEqual(borrado.status_code, 200)
        no_existe = self.cliente.get(f"/api/estudiantes/{estudiante_id}")
        self.assertEqual(no_existe.status_code, 404)

    def test_estadisticas(self):
        self.crear("Laura", (5.0, 4.7, 4.9))
        self.crear("Carlos", (2.5, 3.0, 2.8))
        datos = self.cliente.get("/api/estadisticas").get_json()
        self.assertEqual(datos["total"], 2)
        self.assertEqual(datos["aprobados"], 1)
        self.assertEqual(datos["mejor_estudiante"]["nombre"], "Laura")


if __name__ == "__main__":
    unittest.main()
