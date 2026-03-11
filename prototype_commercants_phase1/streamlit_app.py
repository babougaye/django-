import streamlit as st
import requests
import pandas as pd

API_BASE = st.secrets.get('API_BASE', 'http://127.0.0.1:8000/api')

st.set_page_config(page_title='Tableau Commerçant - Prototype', layout='wide')
st.title('Tableau de bord commerçants - Prototype')

if st.sidebar.button('Rafraîchir données'):
    st.experimental_rerun()

try:
    r = requests.get(f"{API_BASE}/products/")
    products = r.json()
except Exception:
    st.error('Impossible de joindre l\'API. Vérifie que le backend tourne.')
    products = []

products_df = pd.DataFrame(products)
st.header('Produits')
if not products_df.empty:
    st.dataframe(products_df[['id','name','price']])
else:
    st.info('Aucun produit trouvé.')

st.header('Enregistrer une vente')
if products:
    prod_id = st.selectbox('Produit', options=[p['id'] for p in products], format_func=lambda x: next((p['name'] for p in products if p['id']==x), ''))
    qty = st.number_input('Quantité', min_value=0.0, value=1.0)
    price = st.number_input('Prix unitaire', min_value=0.0, value=100.0)
    if st.button('Enregistrer la vente'):
        payload = {'product_id': prod_id, 'quantity': qty, 'price': price}
        resp = requests.post(f"{API_BASE}/sales/", json=payload)
        if resp.status_code in (200,201):
            st.success('Vente enregistrée ✅')
        else:
            st.error(f"Erreur: {resp.status_code} - {resp.text}")

st.header('Résumé 30 derniers jours')
try:
    res = requests.get(f"{API_BASE}/sales/sales_summary/")
    if res.status_code==200:
        st.write(res.json())
except Exception:
    st.info('Résumé non disponible')

st.header('Prévision des ventes (7 jours)')
try:
    res = requests.get(f"{API_BASE}/sales/forecast/")
    if res.status_code==200:
        forecast = pd.DataFrame(res.json()['forecast'])
        st.dataframe(forecast)
        st.line_chart(forecast.set_index('ds')['yhat'])
except Exception:
    st.info('Prévision non disponible')
