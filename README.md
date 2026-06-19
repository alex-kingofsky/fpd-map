# GIS Map Viewer

Desktop GIS viewer sviluppato in Python con:

- PySide6
- Folium
- Pandas
- Qt WebEngine

Il software permette di:

- caricare file geografici
- visualizzare marker su mappa interattiva
- gestire dati tramite DataFrame pandas
- utilizzare una GUI desktop modulare basata su DockWidget

---

# Features

## Supporto File

Attualmente supportati:

- CSV
- XML

Architettura predisposta per:

- GeoJSON
- GPX
- KML
- Shapefile

---

# Tecnologie Utilizzate

## GUI

- PySide6
- Qt6
- QDockWidget
- QWebEngineView

## GIS / Mapping

- Folium
- Leaflet

## Data Processing

- Pandas

---

# Screenshot Concept

Layout applicazione:

```text
+------------------------------------------------+
| Menu                                           |
+------------+-------------------+---------------+
|            |                   |               |
| Tools      |                   | Marker List   |
|            |       MAPPA       |               |
|            |                   |               |
+------------+-------------------+---------------+
| Log                                           |
+------------------------------------------------+
```

---

# Architettura Progetto

```text
src/
│
├── main.py
│
├── gui/
│   └── main_window.py
│
├── loaders/
│   ├── csv_loader.py
│   ├── xml_loader.py
│   └── loader_factory.py
│
├── services/
│   └── dataframe_service.py
│
├── map/
│   └── map_manager.py
│
└── models/
    └── marker_model.py
```

---

# Filosofia Architetturale

## GUI
Gestisce:

- widget
- dock
- eventi utente
- rendering mappa

---

## Loaders
Responsabilità:

```text
FILE -> DATAFRAME
```

Supportano parsing indipendente dai componenti grafici.

---

## Services
Responsabilità:

```text
DATAFRAME -> DATAFRAME PROCESSATO
```

Gestiscono:

- validazione
- pulizia dati
- normalizzazione
- elaborazioni GIS

---

## Map Manager
Responsabilità:

```text
DATAFRAME -> MAPPA
```

Gestisce:

- marker
- cluster
- layer
- rendering HTML Folium

---

# Installazione

## Clone Repository

```bash
git clone https://github.com/your-repository/gis-map-viewer.git
```

---

## Creazione Virtual Environment

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
venv\\Scripts\\activate
```

---

## Installazione Dipendenze

```bash
pip install -r requirements.txt
```

---

# requirements.txt

```text
PySide6
PySide6-WebEngine
pandas
folium
```

---

# Avvio Applicazione

```bash
python src/main.py
```

---

# Formato CSV Supportato

```csv
nome,lat,lon
Roma,41.90,12.49
Milano,45.46,9.19
```

---

# Formato XML Supportato

```xml
<markers>

    <marker>
        <nome>Roma</nome>
        <lat>41.90</lat>
        <lon>12.49</lon>
    </marker>

    <marker>
        <nome>Milano</nome>
        <lat>45.46</lat>
        <lon>9.19</lon>
    </marker>

</markers>
```

---

# Roadmap

## GIS

- [ ] GeoJSON support
- [ ] GPX support
- [ ] KML support
- [ ] Heatmaps
- [ ] Routing
- [ ] Geofencing
- [ ] Coordinate conversion

## UI

- [ ] Layer explorer
- [ ] Search marker
- [ ] Theme manager
- [ ] Toolbar GIS
- [ ] Workspace persistence

## Advanced

- [ ] SQLite/PostGIS integration
- [ ] Realtime feeds
- [ ] Radar integration
- [ ] TCP/UDP support
- [ ] Offline tiles

---

# Obiettivi del Progetto

Il progetto nasce con l'obiettivo di creare una base modulare e scalabile per applicazioni:

- GIS desktop
- radar visualization
- map analysis
- realtime geographic monitoring

con architettura pulita e facilmente estendibile.

---

# Licenza

MIT License

---

# Autore

Developed with Python + Qt + Folium
