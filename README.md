# 🚕 Urban Routes - Automatización de Pruebas QA

## 👩‍💻 Autora
Yeni Maritza Muñoz Rodríguez  
🔗 GitHub: https://github.com/munozyenimaritza-tech

---

## 📌 Descripción del Proyecto
Este proyecto contiene pruebas automatizadas para la aplicación Urban Routes. El objetivo es verificar el correcto funcionamiento del proceso de solicitud de un taxi, desde la selección de la ruta hasta la visualización de la información del conductor.

Se implementaron nueve pruebas automatizadas para validar diferentes funcionalidades de la aplicación.
---
##  Requisitos

- Python instalado.
- Google Chrome instalado.
- PyCharm u otro editor compatible con Python.
- Selenium.
- Pytest.

---

## 🛠️ Tecnologías Utilizadas

- Python: lenguaje de programación utilizado para desarrollar las pruebas.
- Selenium WebDriver: herramienta para automatizar las interacciones con el navegador.
- Pytest: framework utilizado para ejecutar y organizar las pruebas.
- PyCharm: entorno de desarrollo integrado (IDE).
- Page Object Model (POM): patrón de diseño utilizado para separar los localizadores y métodos de interacción con la página de los casos de prueba.
- Localizadores de Selenium: uso de ID, CSS Selector y XPath para identificar elementos de la interfaz.
- Esperas explícitas: uso de WebDriverWait y expected_conditions para esperar a que los elementos estén disponibles.
- Aserciones: validación de los resultados esperados en cada prueba.

---

## 🧱 Pruebas Implementadas

1. Pruebas implementadas
2. Establecer la ruta.
3. Seleccionar la tarifa Comfort.
4. Agregar y confirmar el número de teléfono.
5. Agregar una tarjeta bancaria.
6. Escribir un mensaje para el conductor.
7. Activar la opción de manta y pañuelos.
8. Solicitar dos helados.
9. Verificar la aparición del modal de búsqueda y esperar a que finalice el tiempo de búsqueda y aparezca la información del conductor

---

## Ejecución de las pruebas

1. Para ejecutar todas las pruebas, abrir una terminal en el directorio raíz del proyecto y ejecutar:
- pytest TestUrbanRoutes.py
2. Para ejecutar una prueba individual:
- pytest TestUrbanRoutes.py::TestUrbanRoutes::test_1_set_route

---

## Estructura del proyecto

- TestUrbanRoutes.py: contiene los nueve casos de prueba automatizados.

- UrbanRoutesPage.py: contiene los localizadores y métodos para interactuar con la aplicación.

- data.py: contiene los datos utilizados durante las pruebas.

- README.md: documentación del proyecto.