# Prototype Phase 1 - Tableau de bord commerçants

## Installation rapide
1. Crée un environnement virtuel :
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate   # Windows
   ```
2. Installe les dépendances :
   ```bash
   pip install -r requirements.txt
   ```
3. Initialise la base Django :
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
4. Lance l'interface Streamlit :
   ```bash
   streamlit run streamlit_app.py
   ```

## API
- `GET /api/products/`
- `GET /api/stocks/low_stock/`
- `GET /api/sales/sales_summary/`
- `GET /api/sales/forecast/`

## Notes
- Phase 1 inclut gestion produits, ventes, stock + prévision Prophet.
