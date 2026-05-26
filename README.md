# TUP - Organización Empresarial 2026
## Análisis de Ventas de una Pequeña Empresa

**Materia:** Organización Empresarial  
**Institución:** Universidad Tecnológica Nacional - TUP Modalidad a Distancia  
**Año Lectivo:** 2026

---

## Integrantes

| Rol | Nombre | Issue |
|-----|--------|-------|
| P1 - Líder y Organizador (Hugo) | Facundo González | TOT-1 |
| P2 - Desarrollador Técnico (Paco) | Facundo González | TOT-2 |
| P3 - Revisor y QA (Luis) | Facundo González | TOT-3 |

---

## Descripción del Proyecto

Se eligió el escenario B: Análisis de Ventas de una Pequeña Empresa 
El script procesa un dataset en formato .CSV y genera indicadores básicos de desempeño comercial.

## Dataset

Archivo: `datos/dataset.csv`  
Fuente: [gist.github.com/khanusama20](https://gist.github.com/khanusama20/ee33c2869dd5cf3cebdf020be1ca43f6)  
Columnas: `id`, `sales_date`, `sales_amount`  
Modificacion: Para este trabajo solo se utilizaron los primeros 3 meses de registros.

## Cómo ejecutar

1. Clonar el repositorio:
```bash
git clone https://github.com/faksho/tupad-oe-tpu4.git
```

2. Instalar dependencias:
```bash
pip install pandas matplotlib
```

3. Ejecutar el script desde la raíz del proyecto:
```bash
python scripts/analisis_ventas.py
```

Los resultados se guardan en el directorio `/resultados`.
