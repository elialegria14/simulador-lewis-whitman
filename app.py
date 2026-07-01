import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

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
# Físicamente: r = espesor/difusividad. Mayor velocidad -> menor espesor -> menor r. 
# Mayor viscosidad -> mayor espesor de película -> mayor r.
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

# Distribución en la App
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

# --- REPORTE CON COMPATIBILIDAD DE GRÁFICO ---
html_template = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset='utf-8'>
    <style>
        body {{ font-family: Arial, sans-serif; color: #2d3748; margin: 40px; line-height: 1.6; }}
        .header {{ border-bottom: 3px solid #1a365d; padding-bottom: 12px; margin-bottom: 25px; }}
        h1 {{ color: #1a365d; margin: 0; font-size: 22px; }}
        .section {{ color: #2b6cb0; font-size: 16px; margin-top: 25px; font-weight: bold; border-left: 4px solid #2b6cb0; padding-left: 8px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 15px; }}
        th {{ background-color: #2b6cb0; color: white; padding: 10px; text-align: left; }}
        td {{ padding: 10px; border: 1px solid #e2e8f0; }}
        tr:nth-child(even) td {{ background-color: #f7fafc; }}
        .highlight td {{ background-color: #ebf8ff; font-weight: bold; color: #2b6cb0; }}
    </style>
</head>
<body>
    <div class='header'>
        <h1>Reporte de Simulación Avanzada: Lewis-Whitman</h1>
        <p>Análisis de Sensibilidad Hidrodinámica (Viscosidad y Velocidad)</p>
    </div>
    
    <div class='section'>1. Variables Operativas y Propiedades del Fluido</div>
    <table>
        <tr><td>Velocidad de Flujo Seleccionada</td><td>{velocidad:.2f} m/s</td></tr>
        <tr><td>Viscosidad Dinámica del Sistema</td><td>{viscosidad:.2f} cP</td></tr>
        <tr><td>Resistencia Resultante Película de Gas (rG)</td><td>{R_G:.2f}</td></tr>
        <tr><td>Resistencia Resultante Película de Líquido (rL)</td><td>{R_L:.2f}</td></tr>
    </table>

    <div class='section'>2. Concentraciones e Interfase</div>
    <table>
        <tr><td>Concentración Seno Gas (CG)</td><td>{C_G:.2f}</td></tr>
        <tr><td>Concentración Seno Líquido (CL)</td><td>{C_L:.2f}</td></tr>
        <tr class='highlight'><td>Concentración Interfase Gas (CGi)</td><td>{C_Gi:.3f}</td></tr>
        <tr class='highlight'><td>Concentración Interfase Líquido (CLi)</td><td>{C_Li:.3f}</td></tr>
        <tr class='highlight'><td>Flujo Neto Transferido (J)</td><td>{Flux:.3f}</td></tr>
    </table>

    <div class='section'>3. Nota para la Exposición Visual</div>
    <p><i>Nota académica: Para anexar de forma exacta la captura del gráfico actual en tu reporte impreso, puedes hacer clic derecho sobre la gráfica del simulador web, seleccionar "Guardar imagen como" e incluirla junto a esta hoja de datos.</i></p>
</body>
</html>
"""

st.sidebar.markdown("---")
st.sidebar.subheader("📄 Reporte de Datos")
st.sidebar.download_button(
    label="Descargar Reporte (HTML / PDF)",
    data=html_template,
    file_name="reporte_avanzado_lewis_whitman.html",
    mime="text/html"
)