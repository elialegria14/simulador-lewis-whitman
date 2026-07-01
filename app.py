import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import base64

# Configuración estética de la interfaz web
st.set_page_config(page_title="Simulador Lewis-Whitman", layout="wide")

st.title("🔬 Simulador de la Teoría de la Doble Película (Lewis-Whitman)")
st.markdown("""
Este simulador interactivo calcula de manera exacta los perfiles de concentración y los flujos de transferencia de masa para un sistema gas-líquido en estado estacionario.
Modifica los parámetros en la barra lateral para observar dinámicamente el comportamiento del sistema y descargar un reporte académico.
""")

# --- BARRA LATERAL: ENTRADA DE DATOS ---
st.sidebar.header("📥 Parámetros de Entrada")

C_G = st.sidebar.slider("Concentración en el seno del Gas (CG)", 0.1, 10.0, 8.0, 0.1)
C_L = st.sidebar.slider("Concentración en el seno del Líquido (CL)", 0.1, 10.0, 2.0, 0.1)
m = st.sidebar.slider("Coeficiente de reparto de Henry (m = CGi / CLi)", 0.5, 3.0, 1.5, 0.1)

st.sidebar.subheader("Resistencias de Película")
R_G = st.sidebar.slider("Resistencia de la fase gaseosa (rG)", 0.1, 5.0, 1.0, 0.1)
R_L = st.sidebar.slider("Resistencia de la fase líquida (rL)", 0.1, 5.0, 2.0, 0.1)

# --- CÁLCULOS MATEMÁTICOS CIENTÍFICOS ---
# De la continuidad del flujo: J = (CG - CGi)/RG = (CLi - CL)/RL  y el equilibrio: CGi = m * CLi
C_Li = (C_G + (R_G / R_L) * C_L) / (m + (R_G / R_L))
C_Gi = m * C_Li
Flux = (C_G - C_Gi) / R_G

# --- DISEÑO DE LA GRÁFICA PROFESIONAL ---
fig, ax = plt.subplots(figsize=(8, 5))

# Definición de coordenadas del espacio físico
x_gas_seno = np.linspace(-2, -1, 10)
x_gas_pelicula = np.linspace(-1, 0, 10)
x_liq_pelicula = np.linspace(0, 1, 10)
x_liq_seno = np.linspace(1, 2, 10)

# Dibujar las líneas del perfil de concentración
ax.plot(x_gas_seno, [C_G]*10, color='#1A365D', linestyle='-', label="Seno del Gas (Turbulento)", linewidth=3)
ax.plot(x_gas_pelicula, np.linspace(C_G, C_Gi, 10), color='#2B6CB0', linestyle='--', label="Película de Gas (Difusión)", linewidth=2)
ax.plot(x_liq_pelicula, np.linspace(C_Li, C_L, 10), color='#C53030', linestyle='--', label="Película de Líquido (Difusión)", linewidth=2)
ax.plot(x_liq_seno, [C_L]*10, color='#9B2C2C', linestyle='-', label="Seno del Líquido (Turbulento)", linewidth=3)

# Líneas guía de fronteras de fase e Interfase central
ax.axvline(x=-1, color='#CBD5E0', linestyle=':', alpha=0.8)
ax.axvline(x=0, color='#2D3748', linestyle='-', linewidth=2.5, label="Interfase Física")
ax.axvline(x=1, color='#CBD5E0', linestyle=':', alpha=0.8)

# Marcar con precisión los puntos de concentración en la interfase
ax.scatter([0, 0], [C_Gi, C_Li], color='#4A5568', zorder=5, s=60)
ax.text(0.05, C_Gi + 0.1, f'CGi = {C_Gi:.2f}', fontsize=10, color='#2B6CB0', fontweight='bold')
ax.text(0.05, C_Li - 0.25, f'CLi = {C_Li:.2f}', fontsize=10, color='#C53030', fontweight='bold')

# Configuración visual y etiquetas del gráfico
ax.set_title("Perfil de Concentraciones (Modelo de la Doble Película de Lewis-Whitman)", fontsize=11, fontweight='bold', pad=15)
ax.set_ylabel("Concentración (C)", fontsize=10, fontweight='bold')
ax.set_xticks([-1.5, -0.5, 0, 0.5, 1.5])
ax.set_xticklabels(['Seno Gas', 'Película Gas', 'Interfase', 'Película Líq.', 'Seno Líq.'], fontsize=9)
ax.set_ylim(0, max(C_G, C_L) + 1.5)
ax.grid(True, linestyle=':', alpha=0.5)
ax.legend(loc='upper right', fontsize=8)

# Distribución en columnas en la aplicación web
col1, col2 = st.columns([2, 1])

with col1:
    st.pyplot(fig)

with col2:
    st.markdown("### 📊 Resultados del Sistema")
    st.metric(label="Concentración Interfase Gas (CGi)", value=f"{C_Gi:.3f}")
    st.metric(label="Concentración Interfase Líquido (CLi)", value=f"{C_Li:.3f}")
    st.metric(label="Flujo de Masa de Transferencia (J)", value=f"{Flux:.3f}")
    
    # Explicación breve interactiva para la exposición
    st.info(f"""
    💡 **Análisis de Control:**
    La resistencia total está distribuida en ambas películas. Actualmente, el flujo neto transferido es **{Flux:.3f}** unidades de masa por unidad de área y tiempo. Modifica las resistencias para observar cuál fase ofrece mayor impedancia al transporte.
    """)

# --- GENERACIÓN DE REPORTE ACADÉMICO ---
html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset='utf-8'>
    <style>
        body {{ font-family: Arial, sans-serif; color: #2d3748; margin: 40px; line-height: 1.6; }}
        .header {{ border-bottom: 3px solid #1a365d; padding-bottom: 12px; margin-bottom: 25px; }}
        h1 {{ color: #1a365d; margin: 0; font-size: 24px; text-transform: uppercase; }}
        .subtitle {{ color: #4a5568; font-size: 14px; margin-top: 5px; font-style: italic; }}
        .section {{ color: #2b6cb0; font-size: 16px; margin-top: 25px; margin-bottom: 10px; font-weight: bold; border-left: 4px solid #2b6cb0; padding-left: 8px; }}
        p {{ text-align: justify; font-size: 13px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 15px; margin-bottom: 20px; }}
        th {{ background-color: #2b6cb0; color: white; padding: 10px; text-align: left; font-size: 13px; }}
        td {{ padding: 10px; border: 1px solid #e2e8f0; font-size: 13px; }}
        tr:nth-child(even) td {{ background-color: #f7fafc; }}
        .highlight td {{ background-color: #ebf8ff; font-weight: bold; color: #2b6cb0; }}
        .formula {{ background-color: #f7fafc; border: 1px solid #e2e8f0; padding: 10px; text-align: center; font-style: italic; font-size: 14px; margin: 15px 0; color: #1a365d; }}
    </style>
</head>
<body>
    <div class='header'>
        <h1>Reporte de Simulación: Fenómenos de Transporte</h1>
        <div class='subtitle'>Modelo de la Doble Película de Lewis-Whitman en Estado Estacionario</div>
    </div>
    
    <div class='section'>1. Fundamento Teórico</div>
    <p>La teoría de la doble película propuesta por Lewis y Whitman asume la existencia de dos películas delgadas fluidas e inmóviles a ambos lados de la interfase. El transporte de materia a través de estas películas se da exclusivamente por difusión molecular, mientras que el seno de las fases gaseosa y líquida se considera perfectamente mezclado debido a corrientes convectivas.</p>
    
    <div class='section'>2. Continuidad del Flujo de Masa</div>
    <p>En estado estacionario, el flujo neto de transferencia (J) permanece constante a través de ambas películas, satisfaciendo la relación de resistencias en serie y el equilibrio termodinámico dictado por la constante de reparto de la Ley de Henry (m):</p>
    <div class='formula'>J = (CG - CGi) / rG = (CLi - CL) / rL &nbsp;&nbsp;&nbsp;&nbsp;|&nbsp;&nbsp;&nbsp;&nbsp; CGi = m &times; CLi</div>
    
    <div class='section'>3. Protocolo de Datos y Resultados Registrados</div>
    <table>
        <thead>
            <tr><th>Variable / Parámetro de Operación</th><th>Valor Registrado</th></tr>
        </thead>
        <tbody>
            <tr><td>Concentración en el Seno del Gas (CG)</td><td>{C_G:.2f}</td></tr>
            <tr><td>Concentración en el Seno del Líquido (CL)</td><td>{C_L:.2f}</td></tr>
            <tr><td>Coeficiente de Equilibrio de Henry (m)</td><td>{m:.2f}</td></tr>
            <tr><td>Resistencia de la Película Gaseosa (rG)</td><td>{R_G:.2f}</td></tr>
            <tr><td>Resistencia de la Película Líquida (rL)</td><td>{R_L:.2f}</td></tr>
            <tr class='highlight'><td>Concentración en Interfase - Lado Gas (CGi)</td><td>{C_Gi:.3f}</td></tr>
            <tr class='highlight'><td>Concentración en Interfase - Lado Líquido (CLi)</td><td>{C_Li:.3f}</td></tr>
            <tr class='highlight'><td>Flujo de Transferencia de Masa Calculado (J)</td><td>{Flux:.3f}</td></tr>
        </tbody>
    </table>
    
    <div class='section'>4. Conclusión del Ensayo</div>
    <p>Los datos demuestran la validez del gradiente lineal de concentración dentro de las regiones laminares. La diferencia de concentraciones en la interfase física evidencia el equilibrio dinámico del sistema fluido, permitiendo evaluar de forma cuantitativa cuál fase controla el proceso global de absorción o desorción.</p>
    
    <p style='margin-top:40px; font-size:11px; color:#718096; text-align:center;'>Emitido por el Simulador de Fenómenos de Transporte. Para guardar en formato PDF, use la opción 'Guardar como PDF' en el menú de impresión de su navegador.</p>
</body>
</html>
"""

st.sidebar.markdown("---")
st.sidebar.subheader("📄 Reporte Académico")
st.sidebar.download_button(
    label="Descargar Reporte (Formato PDF / HTML)",
    data=html_template,
    file_name="reporte_lewis_whitman.html",
    mime="text/html"
)