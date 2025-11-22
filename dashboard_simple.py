#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dashboard de Análisis de Ventas - Versión Simplificada
Curso: Diseño Funcional - Semestre VIII
FESC - Ingeniería de Software
Fecha: 21 de Noviembre de 2025

INSTRUCCIONES:
-------------
1. Lee todo el código antes de empezar
2. Completa las secciones marcadas con TODO
3. Ejecuta el código paso a paso para verificar
4. Personaliza colores y estilos al final
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ============================================================================
# PASO 1: CARGAR LOS DATOS
# ============================================================================
print("=" * 60)
print("PASO 1: CARGANDO DATOS")
print("=" * 60)

# Cargar los datos del archivo CSV real
df = pd.read_csv('sales_data_2024.csv')

# Convertir la columna Date a formato datetime para mejor manejo
df['Date'] = pd.to_datetime(df['Date'])

print("✅ Datos cargados")
print(f"   Total de registros: {len(df)}")
print(f"   Columnas: {df.columns.tolist()}")

# ============================================================================
# PASO 2: PREPARAR LA FIGURA PRINCIPAL
# ============================================================================
print("\n" + "=" * 60)
print("PASO 2: CREANDO DASHBOARD")
print("=" * 60)

# Crear una figura grande para nuestro dashboard
fig = plt.figure(figsize=(16, 9))
fig.suptitle('DASHBOARD DE VENTAS - DISEÑO FUNCIONAL',
             fontsize=18, fontweight='bold', color='#C5282F', y=0.98)

# ============================================================================
# PASO 3: CREAR 4 GRÁFICAS BÁSICAS
# ============================================================================

# ------------------------------------
# GRÁFICA 1: Ventas por Producto (Superior Izquierda)
# ------------------------------------
ax1 = plt.subplot(2, 2, 1)  # 2 filas, 2 columnas, posición 1

# TODO: Calcula las ventas totales por producto
# Pista: usa df.groupby('Product')['Sales'].sum()
ventas_por_producto = df.groupby('Product')['Sales'].sum()

# Crear gráfica de barras con mejor visualización
x_pos = range(len(ventas_por_producto))
ax1.bar(x_pos, ventas_por_producto.values, color='#0077BE', alpha=0.8)
ax1.set_xticks(x_pos)
ax1.set_xticklabels(ventas_por_producto.index, rotation=45, ha='right', fontsize=8)
ax1.set_title('Ventas por Producto', fontsize=12, fontweight='bold', pad=10)
ax1.set_ylabel('Ventas ($)', fontsize=10)
ax1.tick_params(axis='y', labelsize=9)
ax1.grid(axis='y', alpha=0.3, linestyle='--')
# Formatear valores del eje Y en millones
ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

print("✅ Gráfica 1: Ventas por Producto creada")

# ------------------------------------
# GRÁFICA 2: Distribución por Región (Superior Derecha)
# ------------------------------------
ax2 = plt.subplot(2, 2, 2)  # 2 filas, 2 columnas, posición 2

# TODO: Calcula las ventas por región
ventas_por_region = df.groupby('Region')['Sales'].sum()

# Crear gráfica de pastel con mejor visualización
colores = ['#C5282F', '#0077BE', '#28A745', '#FFC107', '#6C757D']
wedges, texts, autotexts = ax2.pie(ventas_por_region.values,
        labels=ventas_por_region.index,
        colors=colores,
        autopct='%1.1f%%',
        startangle=90,
        textprops={'fontsize': 10})
# Hacer los porcentajes más legibles
for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(10)
ax2.set_title('Distribución por Región', fontsize=12, fontweight='bold', pad=10)

print("✅ Gráfica 2: Distribución por Región creada")

# ------------------------------------
# GRÁFICA 3: Tendencia de Ventas (Inferior Izquierda)
# ------------------------------------
ax3 = plt.subplot(2, 2, 3)  # 2 filas, 2 columnas, posición 3

# TODO: Calcula las ventas diarias
ventas_diarias = df.groupby('Date')['Sales'].sum()

# Crear gráfica de líneas con mejor visualización
ax3.plot(ventas_diarias.index, ventas_diarias.values,
         color='#28A745', linewidth=2.5, marker='o', markersize=3, alpha=0.8)
ax3.set_title('Tendencia de Ventas Diarias', fontsize=12, fontweight='bold', pad=10)
ax3.set_xlabel('Fecha', fontsize=10)
ax3.set_ylabel('Ventas ($)', fontsize=10)
ax3.grid(True, alpha=0.3, linestyle='--')
# Formatear fechas y valores
ax3.tick_params(axis='x', rotation=45, labelsize=8)
ax3.tick_params(axis='y', labelsize=9)
ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
# Reducir número de fechas mostradas
import matplotlib.dates as mdates
ax3.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
ax3.xaxis.set_major_formatter(mdates.DateFormatter('%d-%b'))

print("✅ Gráfica 3: Tendencia de Ventas creada")

# ------------------------------------
# GRÁFICA 4: Top 5 Productos (Inferior Derecha)
# ------------------------------------
ax4 = plt.subplot(2, 2, 4)  # 2 filas, 2 columnas, posición 4

# TODO: Obtén el top 5 de productos más vendidos
# Pista: usa .nlargest(5) después de agrupar
top_5_productos = ventas_por_producto.nlargest(5)

# Crear gráfica de barras horizontales con mejor visualización
y_pos = range(len(top_5_productos))
bars = ax4.barh(y_pos, top_5_productos.values, color='#DC3545', alpha=0.8)
ax4.set_yticks(y_pos)
ax4.set_yticklabels(top_5_productos.index, fontsize=10)
ax4.set_title('Top 5 Productos Más Vendidos', fontsize=12, fontweight='bold', pad=10)
ax4.set_xlabel('Ventas ($)', fontsize=10)
ax4.tick_params(axis='x', labelsize=9)
ax4.grid(axis='x', alpha=0.3, linestyle='--')
ax4.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
# Agregar valores al final de cada barra
for i, (bar, value) in enumerate(zip(bars, top_5_productos.values)):
    ax4.text(value, i, f' ${value/1e6:.1f}M', va='center', fontsize=9)

print("✅ Gráfica 4: Top 5 Productos creada")

# ============================================================================
# PASO 4: AJUSTAR EL LAYOUT
# ============================================================================
plt.tight_layout(rect=[0, 0, 1, 0.97])  # Dejar espacio para el título principal

# ============================================================================
# PASO 5: GUARDAR Y MOSTRAR
# ============================================================================
print("\n" + "=" * 60)
print("PASO 5: GUARDANDO DASHBOARD")
print("=" * 60)

# Guardar el dashboard como imagen de alta calidad
plt.savefig('mi_dashboard_ventas.png', dpi=200, bbox_inches='tight', facecolor='white')
print("✅ Dashboard guardado como 'mi_dashboard_ventas.png'")

# Mostrar el dashboard con ajuste automático
plt.show()

print("\n" + "=" * 60)
print("¡FELICITACIONES! HAS COMPLETADO TU PRIMER DASHBOARD")
print("=" * 60)

# ============================================================================
# EJERCICIOS ADICIONALES (OPCIONAL)
# ============================================================================
"""
RETOS PARA MEJORAR TU DASHBOARD:
--------------------------------
1. Cambia los colores de las gráficas
2. Agrega más información a los títulos
3. Modifica el tamaño de la figura
4. Experimenta con diferentes tipos de gráficas
5. Agrega una quinta gráfica con información adicional

PREGUNTAS DE COMPRENSIÓN:
-------------------------
1. ¿Qué hace la función groupby()?
2. ¿Para qué sirve tight_layout()?
3. ¿Cómo cambiarías el tamaño de la figura?
4. ¿Qué diferencia hay entre plot() y bar()?
5. ¿Cómo agregarías una leyenda a las gráficas?
"""