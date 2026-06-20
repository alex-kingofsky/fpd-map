# Struttura Progetto Consigliata

```text
├── assets/
│   └── icons/
│       └── marker.svg
│
├── config/
│   └── settings.json
│
├── src/
│   ├── main.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── app_config.py
│   │
│   ├── gui/
│   │   ├── __init__.py
│   │   └── main_windows.py
│   │
│   ├── loaders/
│   │   ├── __init__.py
│   │   ├── csv_loader.py
│   │   ├── xml_loader.py
│   │   └── loader_factory.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── dataframe_service.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── marker_model.py
│   │
│   └── map/
│       ├── __init__.py
│       └── map_manager.py
│
├── requirements.txt
├── README.md
└── .gitignore

```

# Descrizione

## main.py
Punto di ingresso dell'applicazione.

Responsabilità:
- Avvio QApplication
- Creazione MainWindow
- Start event loop Qt

---

## gui/main_window.py
Contiene tutta la GUI principale.

Responsabilità:
- MenuBar
- Toolbar
- DockWidget
- Gestione eventi utente
- Visualizzazione mappa

---

## loaders/csv_loader.py
Gestione import file CSV.

Responsabilità:
- Apertura CSV
- Validazione colonne
- Conversione in DataFrame pandas

---

## loaders/xml_loader.py
Gestione import file XML.

Responsabilità:
- Parsing XML
- Estrazione nodi
- Conversione in DataFrame pandas

---

## map/map_manager.py
Gestione rendering Folium.

Responsabilità:
- Creazione mappa
- Marker
- Cluster
- Layer
- Zoom automatico
- Export HTML

---

# Evoluzioni Future

Possibili estensioni:

- Supporto GeoJSON
- Supporto GPX
- Supporto KML
- Marker clustering
- Heatmap
- Routing
- Layer multipli
- Filtri geografici
- Database SQLite/PostGIS
- Integrazione GIS
- Download tile offline

---

# Architettura Consigliata

Approccio suggerito:

- UI separata dalla logica
- Loader indipendenti
- Map manager dedicato
- DataFrame come formato comune

Questo rende il software:

- più manutenibile
- più scalabile
- più semplice da debuggare
- più semplice da estendere
