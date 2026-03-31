import streamlit as st
import pandas as pd
import plotly.express as px

# Sayfa Genişlik Ayarı
st.set_page_config(page_title="Billionaires Analysis 2024", layout="wide")

# --- VERİ YÜKLEME VE TEMİZLEME FONKSİYONU ---
@st.cache_data
def load_and_clean():
    # Dosya ismini kontrol et (Billionaires.csv veya Billionaire.csv)
    try:
        df = pd.read_csv('Billionaire.csv')
    except:
        df = pd.read_csv('Billionaire.csv')
        
    # NetWorth sütunundaki $, B ve virgülleri temizle (Notebook hatasını çözer)
    df['NetWorth'] = df['NetWorth'].astype(str).str.replace(r'[$,B ]', '', regex=True)
    df['NetWorth'] = pd.to_numeric(df['NetWorth'], errors='coerce')
    
    # Eksik verileri temizle
    df = df.dropna(subset=['NetWorth', 'Industry', 'Country'])
    return df

# Veriyi Hazırla
try:
    df = load_and_clean()

    # --- 1. BAŞLIK VE KAPAK GÖRSELİ ---
    st.title("📊 Billionaires Analysis Project")
    # Notebook'undaki o meşhur teknoloji görseli
    st.image("https://img.odcdn.com.br/wp-content/uploads/2024/08/tecnologia_dinheiro.jpg", use_container_width=True)

    # --- 2. PROJE AMACI (PROJECT AIM) ---
    st.header("🎯 Project Aim and Target")
    st.markdown("""
    The primary objective of this study is to analyze the economic prosperity levels, sectoral concentrations, 
    and sustainability of entrepreneurship ecosystems across countries using global billionaire data. 
    Within the scope of the project, raw data has been transformed into meaningful statistical insights 
    through data cleaning and visualization techniques.
    """)

    # --- 3. SEKTÖREL GÜÇ ANALİZİ (BAR CHART) ---
    st.divider()
    st.header("1. Individual Wealth & Industry Power")
    
    top_10 = df.nlargest(10, 'NetWorth')
    fig_bar = px.bar(top_10, x='Name', y='NetWorth', color='Industry', 
                     title='Top 10 Billionaires: Individual Net Worth',
                     color_discrete_sequence=px.colors.qualitative.Prism)
    st.plotly_chart(fig_bar, use_container_width=True)
    
    st.markdown("""
    **Analysis:** This chart shows that the **Technology** sector creates the highest individual net worths. 
    In technology, a few individuals become "incredibly giant" through a winner-takes-all structure. 
    The massive towers representing names like Bezos or Musk prove that digital innovation is the fastest way 
    to accumulate extreme wealth.
    """)

    # --- 4. SEKTÖREL DAĞILIM (TREEMAP) ---
    st.divider()
    st.header("2. Sectoral Wealth Distribution")
    
    ind_wealth = df.groupby('Industry')['NetWorth'].sum().reset_index()
    fig_tree = px.treemap(ind_wealth, path=['Industry'], values='NetWorth', color='NetWorth',
                          title='Total Cumulative Wealth per Industry',
                          color_continuous_scale='Viridis')
    st.plotly_chart(fig_tree, use_container_width=True)
    
    st.markdown("""
    **Analysis:** While Technology produces the richest individuals, the **Finance & Investments** sector 
    hosts a larger volume of billionaires. In Finance, wealth is more distributed among a greater number of people. 
    This Treemap proves that digital innovation and capital management are the dual engines of the global economy.
    """)

    # --- 5. COĞRAFİ ANALİZ (MAP & PIE) ---
    st.divider()
    st.header("3. Geographic Concentration & Market Share")
    
    col1, col2 = st.columns(2)
    
    with col1:
        map_data = df.groupby('Country').size().reset_index(name='Count')
        fig_map = px.choropleth(map_data, locations="Country", locationmode='country names', 
                                color="Count", title='Billionaire Population Density')
        st.plotly_chart(fig_map, use_container_width=True)
        
    with col2:
        top_5_wealth = df.groupby('Country')['NetWorth'].sum().nlargest(5).reset_index()
        fig_pie = px.pie(top_5_wealth, values='NetWorth', names='Country', 
                         title='Total Wealth Share (Top 5 Nations)',
                         color_discrete_sequence=px.colors.sequential.RdPu_r)
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("""
    **Analysis:** The data reveals a powerful duopoly between the **United States** and **China**. 
    The U.S. doesn't just have more billionaires; it controls the lion's share of the world's total private capital. 
    This dominance highlights superior innovation ecosystems and immense market scales.
    """)

    # --- 6. YAŞ VE SERVET İLİŞKİSİ (SCATTER) ---
    st.divider()
    st.header("4. Demographics: Age vs. Net Worth")
    
    fig_scatter = px.scatter(df, x='Age', y='NetWorth', color='Industry', 
                             title='Relationship Between Age and Wealth', 
                             hover_data=['Name'],
                             color_discrete_sequence=px.colors.qualitative.Dark2)
    st.plotly_chart(fig_scatter, use_container_width=True)

    st.markdown("""
    **Analysis:** There is no strict correlation between age and success. The presence of younger "outliers" 
    proves that disruptive innovation and market timing allow for massive success at any stage of life, 
    breaking traditional seniority-based wealth models.
    """)

    # --- 7. SONUÇ (CONCLUSION) ---
    st.divider()
    st.header("🏁 Final Summary")
    st.success("""
    This data science project demonstrates that global wealth is highly centralized both geographically and industrially. 
    The **United States** and **China** are the undisputed leaders, while the **Technology** sector acts as the 
    primary engine for extreme wealth accumulation. The shift from traditional manufacturing to innovation-based 
    industries marks a new era of global economic concentration driven by digital transformation.
    """)

except Exception as e:
    st.error(f"Error loading data: {e}")
    st.warning("Please ensure 'Billionaires.csv' is in the same folder as this script.")