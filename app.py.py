import streamlit as st
import pandas as pd

# Título de la aplicación
st.title("🔍 Filtro de Datos: MIL, MFL, R2L")

# Subtítulo
st.write("Carga tu archivo CSV y filtra por los valores de MIL, MFL o R2L.")

# Cargar el archivo CSV
uploaded_file = st.file_uploader("Elige el archivo DATOS_aplicacion.csv", type="csv")

if uploaded_file is not None:
    # Leer el archivo
    df = pd.read_csv(uploaded_file)
    
    # Verificar que las columnas existen
    required_columns = ["MIL", "MFL", "R2L"]
    if not all(col in df.columns for col in required_columns):
        st.error("El archivo debe contener las columnas: MIL, MFL, R2L")
    else:
        st.success("✅ Archivo cargado correctamente!")
        
        # Mostrar vista previa
        st.write("### Vista previa de los datos:")
        st.dataframe(df.head(10))
        
        # Selección del filtro
        st.write("### Selecciona el tipo de filtro:")
        filtro_tipo = st.selectbox(
            "Columna a filtrar",
            ["MIL", "MFL", "R2L"]
        )
        
        # Entrada del valor a filtrar
        valor_filtro = st.number_input(
            f"Ingresa el valor exacto para filtrar en {filtro_tipo}",
            value=0.0,
            step=0.01,
            format="%.2f"
        )
        
        # Botón para aplicar el filtro
        if st.button("📊 Aplicar Filtro"):
            # Filtrar el DataFrame
            df_filtrado = df[df[filtro_tipo] == valor_filtro]
            
            if df_filtrado.empty:
                st.warning(f"No se encontraron registros con {filtro_tipo} = {valor_filtro}")
            else:
                st.write(f"### Resultados para {filtro_tipo} = {valor_filtro}:")
                st.dataframe(df_filtrado)
                st.info(f"Total de registros encontrados: {len(df_filtrado)}")
                
                # Opción para descargar el resultado
                csv = df_filtrado.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="⬇️ Descargar resultados como CSV",
                    data=csv,
                    file_name=f"filtrado_{filtro_tipo}_{valor_filtro}.csv",
                    mime="text/csv"
                )
else:
    st.info("👆 Por favor, sube el archivo `DATOS_aplicacion.csv` para comenzar.")