# Automatizaciones con n8n y Excel

Este proyecto implementa flujos de automatización usando **n8n**, integrando **SQL Server**, **Excel (.xlsx)** y scripts en **Python** para generar archivos de pago masivo y reportes validados.

## 🚀 Características
- Extracción de datos desde SQL Server.
- Validación y transformación con Python (pandas).
- Generación automática de archivos Excel listos para contabilidad.
- Chatbot vía webhook para consultas internas.
- Panel web simple para monitoreo y ejecución manual.
- Endpoints en C# .NET para integraciones seguras.

## 📂 Estructura
- `/n8n-flows/` → Flujos exportados de n8n (JSON).
- `/scripts/` → Scripts Python para validación y transformación.
- `/backend/` → API mínima en C# .NET.
- `/web/` → Panel web (HTML/CSS/JS).
- `/examples/` → Plantillas Excel de entrada/salida.

## ⚙️ Instalación rápida
```bash
git clone https://github.com/tu-usuario/automatizaciones-n8n-excel.git
cd automatizaciones-n8n-excel
