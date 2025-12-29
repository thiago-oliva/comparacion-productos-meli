# 📊 Análisis de Precios de Productos en Mercado Libre Argentina

## 🧠 Descripción 

Este proyecto es una iniciativa personal orientada al análisis de datos, cuyo objetivo es
**trackear la evolución de precios de productos en Mercado Libre Argentina**, almacenar
históricos y analizarlos mediante **Power BI**.

El proyecto permite detectar descuentos reales, analizar variaciones de precios en el tiempo
y comparar productos de forma objetiva.

---

## ⚙️ Tecnologías utilizadas

- **Python 3**
- **Playwright** 
- **SQLite** 
- **CSV** 
- **Power BI** 
- **Git / GitHub**

---

## 🔎 Qué datos se recolectan

Por cada producto se almacenan:

- Precio actual
- Precio original (si existe descuento)
- Porcentaje de descuento
- Fecha y hora del scraping
- Envío gratis
- Cantidad de vendidos
- Rating
- Cantidad de reviews

---

## 📊 Dashboard en Power BI

El dashboard incluye:

- KPIs de precio actual, precio original y descuento
- Evolución histórica de precios
- Comparación entre productos
- Análisis de ratings y reviews

---

## 🚀 Ejecución del proyecto

1️⃣ Instalar dependencias:

en terminal:
pip install -r requirements.txt
playwright install

2️⃣ Agregar URLs en products.txt

3️⃣ Ejecutar el scraper:

en terminal:
python main.py

4️⃣ Abrir Power BI y cargar los archivos CSV generados

---

## 🔮 Mejoras futuras

Automatizar la ejecución diaria

almacenar los datos en mysql/sql server.

---

## Imágenes
<img width="1479" height="817" alt="Captura de pantalla (10)" src="https://github.com/user-attachments/assets/9133f153-b48c-4972-a37d-f53332bb7fad" />
<img width="1473" height="812" alt="Captura de pantalla (11)" src="https://github.com/user-attachments/assets/c2413076-8fae-4ae9-82dc-c1e1eddbbf04" />
<img width="1479" height="797" alt="Captura de pantalla (12)" src="https://github.com/user-attachments/assets/d70fd786-0059-4018-b0b0-62ab8afd7453" />
<img width="1477" height="820" alt="Captura de pantalla (13)" src="https://github.com/user-attachments/assets/39940a3e-686a-4220-a23e-43dc72e731c9" />
