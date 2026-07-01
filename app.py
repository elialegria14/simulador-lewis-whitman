import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import io
import base64

# Configuración estética de la interfaz web
st.set_page_config(page_title="Simulador Lewis-Whitman Pro", layout="wide")

st.title("🔬 Simulador Avanzado: Teoría de la Doble Película (Lewis-Whitman)")
st.markdown("""
Este simulador predictivo evalúa el impacto de variables operativas reales (**Viscosidad** y **Velocidad**) sobre los coeficientes de transferencia de masa y el perfil resultante en un sistema Gas-Líquido.
""")

# --- BARRA LATERAL: ENTRADA DE DATOS ---
st.sidebar.header("📥 Parámetros del Sistema")

C_G = st.sidebar.slider("Concentración Seno del Gas (CG)", 0.1, 10.0, 8.0, 0.1)
C_L = st.sidebar.slider("Concentración Seno del Líquido (CL)", 0.1, 10.0, 2.0, 0.1)
m = st.sidebar.slider("Constante de Henry (m = CGi / CLi)", 0.5, 3.0, 1.5, 0.1)

st.sidebar.subheader("⚙️ Variables Hidrodinámicas")
velocidad = st.sidebar.slider("Velocidad del Flujo (m/s)", 0.1, 5.0, 1.5, 0.1)
viscosidad = st.sidebar.slider("Viscosidad Dinámica (cP)", 0.5, 5.0, 1.0, 0.1)

# --- CÁLCULO PREDICTIVO DE RESISTENCIAS ---
R_G_base = 1.0
R_L_base = 2.0

R_G = R_G_base * (viscosidad / (velocidad ** 0.7))
R_L = R_L_base * (viscosidad / (velocidad ** 0.7))

# --- CÁLCULOS CIENTÍFICOS ---
C_Li = (C_G + (R_G / R_L) * C_L) / (m + (R_G / R_L))
C_Gi = m * C_Li
Flux = (C_G - C_Gi) / R_G

# --- DISEÑO DE LA GRÁFICA ---
fig, ax = plt.subplots(figsize=(8, 5))

x_gas_seno = np.linspace(-2, -1, 10)
x_gas_pelicula = np.linspace(-1, 0, 10)
x_liq_pelicula = np.linspace(0, 1, 10)
x_liq_seno = np.linspace(1, 2, 10)

ax.plot(x_gas_seno, [C_G]*10, color='#1A365D', linestyle='-', label="Seno del Gas (Turbulento)", linewidth=3)
ax.plot(x_gas_pelicula, np.linspace(C_G, C_Gi, 10), color='#2B6CB0', linestyle='--', label="Película de Gas (Difusión)", linewidth=2)
ax.plot(x_liq_pelicula, np.linspace(C_Li, C_L, 10), color='#C53030', linestyle='--', label="Película de Líquido (Difusión)", linewidth=2)
ax.plot(x_liq_seno, [C_L]*10, color='#9B2C2C', linestyle='-', label="Seno del Líquido (Turbulento)", linewidth=3)

ax.axvline(x=-1, color='#CBD5E0', linestyle=':', alpha=0.8)
ax.axvline(x=0, color='#2D3748', linestyle='-', linewidth=2.5, label="Interfase Física")
ax.axvline(x=1, color='#CBD5E0', linestyle=':', alpha=0.8)

ax.scatter([0, 0], [C_Gi, C_Li], color='#4A5568', zorder=5, s=60)
ax.text(0.05, C_Gi + 0.1, f'CGi = {C_Gi:.2f}', fontsize=10, color='#2B6CB0', fontweight='bold')
ax.text(0.05, C_Li - 0.25, f'CLi = {C_Li:.2f}', fontsize=10, color='#C53030', fontweight='bold')

ax.set_title("Perfil de Concentraciones Dinámico (Lewis-Whitman)", fontsize=11, fontweight='bold', pad=15)
ax.set_ylabel("Concentración (C)", fontsize=10, fontweight='bold')
ax.set_xticks([-1.5, -0.5, 0, 0.5, 1.5])
ax.set_xticklabels(['Seno Gas', 'Película Gas', 'Interfase', 'Película Líq.', 'Seno Líq.'], fontsize=9)
ax.set_ylim(0, max(C_G, C_L) + 1.5)
ax.grid(True, linestyle=':', alpha=0.5)
ax.legend(loc='upper right', fontsize=8)

# Guardar el gráfico en memoria como base64 para inyectarlo en el reporte
img_buf = io.BytesIO()
plt.savefig(img_buf, format='png', bbox_inches='tight', dpi=150)
img_buf.seek(0)
img_base64 = base64.b64encode(img_buf.read()).decode('utf-8')

# Distribución en la App Web
col1, col2 = st.columns([2, 1])

with col1:
    st.pyplot(fig)

with col2:
    st.markdown("### 📊 Predicciones Hidrodinámicas")
    st.metric(label="Flujo de Transferencia (J)", value=f"{Flux:.3f}")
    st.metric(label="Resistencia Gas Calculada (rG)", value=f"{R_G:.2f}")
    st.metric(label="Resistencia Líquido Calculada (rL)", value=f"{R_L:.2f}")
    
    if velocidad > 3.0:
        st.success("⚡ Alta velocidad: Películas delgadas, transferencia masiva optimizada.")
    elif viscosidad > 3.0:
        st.error("💧 Alta viscosidad: Resistencia crítica incrementada en las películas.")

# --- INTERPRETACIÓN DINÁMICA AUTOMATIZADA SEGÚN LOS RESULTADOS ---
if R_G > R_L:
    analisis_control = "La fase gaseosa ejerce el control mayoritario sobre la transferencia de materia debido a que su resistencia relativa calculada es superior. Cualquier esfuerzo industrial para optimizar el proceso debe enfocarse en aumentar la turbulencia en el lado del gas."
else:
    analisis_control = "La fase líquida ejerce el control limitante del sistema de transporte. La resistencia difusiva de la película líquida domina el proceso global. Se sugiere incrementar la agitación hidrodinámica del líquido para mitigar esta barrera."

# --- DISEÑO DEL REPORTE ACADÉMICO EXTENDIDO ---
html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset='utf-8'>
    <style>
        body {{ font-family: Arial, sans-serif; color: #2d3748; margin: 40px; line-height: 1.6; }}
        .header {{ border-bottom: 3px solid #1a365d; padding-bottom: 12px; margin-bottom: 25px; }}
        h1 {{ color: #1a365d; margin: 0; font-size: 22px; text-transform: uppercase; }}
        .subtitle {{ color: #4a5568; font-size: 14px; margin-top: 5px; font-style: italic; }}
        .section {{ color: #2b6cb0; font-size: 16px; margin-top: 25px; margin-bottom: 10px; font-weight: bold; border-left: 4px solid #2b6cb0; padding-left: 8px; }}
        p {{ text-align: justify; font-size: 13px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 15px; margin-bottom: 20px; }}
        th {{ background-color: #2b6cb0; color: white; padding: 10px; text-align: left; font-size: 13px; }}
        td {{ padding: 10px; border: 1px solid #e2e8f0; font-size: 13px; }}
        tr:nth-child(even) td {{ background-color: #f7fafc; }}
        .highlight td {{ background-color: #ebf8ff; font-weight: bold; color: #2b6cb0; }}
        .center-img {{ text-align: center; margin: 20px 0; }}
        .chart-frame {{ border: 1px solid #cbd5e0; padding: 10px; border-radius: 4px; max-width: 90%; }}
    </style>
</head>
<body>
    <div class='header'>
        <h1>Reporte de Simulación Avanzada: Modelo de Lewis-Whitman</h1>
        <div class='subtitle'>Fenómenos de Transporte — Análisis de Perfiles Dinámicos e Hidrodinámica</div>
    </div>
    
    <div class='section'>1. Fundamento Teórico del Modelo</div>
    <p>La teoría de la doble película formulada por Lewis y Whitman (1924) constituye el pilar conceptual fundamental para comprender la transferencia de materia interfasial entre fases fluidas inmiscibles o parcialmente solubles. El modelo establece de manera axiomática que cuando un gas y un líquido entran en contacto físico, se desarrollan instantáneamente dos películas delgadas de fluido estancado o laminar a ambos lados de la interfase divisoria.</p>
    p>El mecanismo de transporte cambia drásticamente en función de la coordenada espacial: en el seno macroscópico de los fluidos, la transferencia es puramente convectiva debido a regímenes turbulentos avanzados que homogenizan la concentración. No obstante, al cruzar las películas limítrofes, la turbulencia se extingue, obligando al soluto a transferirse únicamente por difusión molecular estricta, lo que da origen a perfiles lineales de concentración estables bajo condiciones de estado estacionario.</p>

    <div class='section'>2. Perfil de Concentraciones Generado</div>
    <div class='center-img'>
        <img class='chart-frame' src='data:image/png;base64,{img_base64}' alt='Perfil de Concentraciones'>
    </div>

    <div class='section'>3. Protocolo de Datos e Indicadores Fisicoquímicos</div>
    <table>
        <thead>
            <tr><th>Variable / Propiedad de Operación</th><th>Valor Registrado</th></tr>
        </thead>
        <tbody>
            <tr><td>Concentración en el Seno del Gas (CG)</td><td>{C_G:.2f} unidades</td></tr>
            <tr><td>Concentración en el Seno del Líquido (CL)</td><td>{C_L:.2f} unidades</td></tr>
            <tr><td>Coeficiente de Equilibrio Térmico de Henry (m)</td><td>{m:.2f}</td></tr>
            <tr><td>Velocidad Lineal de Flujo Simulada</td><td>{velocidad:.2f} m/s</td></tr>
            <tr><td>Viscosidad Dinámica del Fluido</td><td>{viscosidad:.2f} cP</td></tr>
            <tr><td>Resistencia de la Película Gaseosa Calculada (rG)</td><td>{R_G:.2f}</td></tr>
            <tr><td>Resistencia de la Película Líquida Calculada (rL)</td><td>{R_L:.2f}</td></tr>
            <tr class='highlight'><td>Concentración de Interfase Lado Gas (CGi)</td><td>{C_Gi:.3f}</td></tr>
            <tr class='highlight'><td>Concentración de Interfase Lado Líquido (CLi)</td><td>{C_Li:.3f}</td></tr>
            <tr class='highlight'><td>Flujo Neto Global Transferido (J)</td><td>{Flux:.3f} unidades/área·tiempo</td></tr>
        </tbody>
    </table>

    <div class='section'>4. Interpretación de Resultados y Diagnóstico de Control</div>
    <p><b>Análisis Específico del Sistema:</b> {analisis_control}</p>
    <p><b>Efecto de las Variables Hidrodinámicas:</b> Al integrar la velocidad y la viscosidad dentro del simulador predictivo, se comprueba la fundamentación cinemática. Un aumento en la velocidad del flujo ejerce un esfuerzo de corte que deprime el espesor real de la subcapa laminar difusiva, lo cual se traduce directamente en una caída de las resistencias locales y un repunte matemático en el flujo global (J). Inversamente, incrementos en la viscosidad expanden la zona estancada aumentando la fricción molecular interna, desacelerando de este modo la tasa de transferencia del sistema analizado.</p>
    
    <p style='margin-top:40px; font-size:11px; color:#718096; text-align:center;'>Emitido de forma autónoma por la Infraestructura de Simulación de Fenómenos de Transporte.<br>Para archivar en formato digital PDF, presione Ctrl+P y seleccione la opción 'Guardar como PDF'.</p>
</body>
</html>
"""

st.sidebar.markdown("---")
st.sidebar.subheader("📄 Reporte Académico")
st.sidebar.download_button(
    label="Descargar Reporte Completo (PDF/HTML)",
    data=html_template,
    file_name="reporte_lewis_whitman_academico.html",
    mime="text/html"
)