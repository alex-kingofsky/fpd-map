# FPD Map - Architecture

## 1. Scopo del documento

Questo documento descrive l'architettura interna del progetto `fpd-map`.

L'obiettivo principale dell'applicazione è fornire una base modulare per una GUI desktop GIS sviluppata in Python, capace di:

- caricare dati geografici da file
- trasformarli in modelli dominio
- visualizzarli su mappa interattiva
- separare la logica applicativa dalla GUI
- rendere configurabili mappa, marker e tool

---

## 2. Struttura generale del progetto

```text
fpd-map/
│
├── main.py
│
├── assets/
│   └── icons/
│       └── marker.svg
│
├── config/
│   └── settings.json
│
├── src/
│   ├── __init__.py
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
├── ARCHITECTURE.md
└── .gitignore
```

---

## 3. Principi architetturali

Il progetto segue il principio della separazione delle responsabilità.

Ogni modulo ha un compito preciso:

```text
GUI       -> interazione utente
Loaders   -> lettura file
Services  -> elaborazione dati
Models    -> dominio applicativo
Map       -> rendering geografico
Config    -> configurazione applicativa
Assets    -> risorse statiche
```

L'obiettivo è evitare che la finestra principale diventi responsabile di tutto.

La GUI non deve sapere come viene letto un file XML o CSV.
Il map manager non deve sapere come viene validato un DataFrame.
I loader non devono sapere come viene disegnata la mappa.

---

## 4. Flusso dati principale

Il flusso applicativo principale è il seguente:

```text
Utente seleziona file
        ↓
GUI - main_windows.py
        ↓
loader_factory.py
        ↓
csv_loader.py / xml_loader.py
        ↓
DataFrame pandas
        ↓
dataframe_service.py
        ↓
list[Marker]
        ↓
map_manager.py
        ↓
HTML Leafmap/Folium
        ↓
QWebEngineView
```

---

## 5. Entry point

### `main.py`

È il punto di ingresso dell'applicazione.

Responsabilità:

- creare `QApplication`
- istanziare `MainWindow`
- mostrare la finestra principale
- avviare l'event loop Qt

---

## 6. GUI Layer

### `src/gui/main_windows.py`

Contiene la finestra principale dell'applicazione.

Responsabilità:

- creare la finestra Qt
- gestire menu
- gestire dock widget
- ricevere eventi utente
- chiamare i loader
- aggiornare lista marker
- aggiornare la mappa
- mostrare log

La GUI usa:

- `QMainWindow`
- `QDockWidget`
- `QWebEngineView`
- `QListWidget`
- `QTextEdit`
- `QFileDialog`

La GUI non dovrebbe contenere logica di parsing XML, elaborazione GIS o rendering dettagliato della mappa.

---

## 7. Loader Layer

La cartella `src/loaders/` contiene i moduli responsabili della lettura dei file.

I loader trasformano file esterni in `DataFrame`.

Concetto:

```text
File -> DataFrame
```

---

### `csv_loader.py`

Responsabilità:

- leggere file `.csv`
- restituire un `pandas.DataFrame`

Non deve:

- creare marker
- validare la logica dominio
- aggiornare la GUI
- disegnare mappe

---

### `xml_loader.py`

Responsabilità:

- leggere file `.xml`
- interpretare XML AIXM 5.1
- estrarre solo feature `DesignatedPoint`
- restituire un `pandas.DataFrame` con colonne standard

Output atteso:

```text
nome, lat, lon
```

Il loader XML al momento ignora tutte le altre feature AIXM diverse da:

```text
aixm:DesignatedPoint
```

---

### `loader_factory.py`

Responsabilità:

- ricevere un path file
- riconoscere l'estensione
- chiamare il loader corretto

Esempio:

```text
.csv -> csv_loader.py
.xml -> xml_loader.py
```

La GUI chiama solo:

```python
df = load_file(file_name)
```

e non deve conoscere il formato reale del file.

---

## 8. Service Layer

### `src/services/dataframe_service.py`

Contiene la logica applicativa sui dati tabellari.

Concetto:

```text
DataFrame -> DataFrame pulito -> list[Marker]
```

Responsabilità:

- validare colonne obbligatorie
- pulire dati nulli
- convertire coordinate in numerico
- rimuovere duplicati
- convertire il DataFrame in oggetti dominio `Marker`

Colonne obbligatorie:

```text
nome
lat
lon
```

Funzione principale:

```python
dataframe_to_markers(df)
```

Output:

```python
list[Marker]
```

---

## 9. Domain Models

### `src/models/marker_model.py`

Contiene il modello dominio per un marker geografico.

Il modello attuale rappresenta un punto:

```python
@dataclass
class Marker:
    nome: str
    lat: float
    lon: float
```

Responsabilità:

- rappresentare un punto geografico
- validare coordinate
- fornire metodi di serializzazione
- separare il dominio dal rendering grafico

Importante:

```text
Marker
```

non è la stessa cosa di:

```text
folium.Marker
```

`Marker` è un oggetto dominio.
`folium.Marker` è solo la rappresentazione grafica sulla mappa.

---

## 10. Map Layer

### `src/map/map_manager.py`

Gestisce la creazione della mappa.

Responsabilità:

- leggere configurazione mappa
- creare mappa Leafmap/Folium
- aggiungere marker
- applicare icona personalizzata
- abilitare tool mappa
- restituire HTML da visualizzare in `QWebEngineView`

Concetto:

```text
list[Marker] -> HTML mappa
```

La GUI non conosce i dettagli di Leafmap/Folium.
La GUI riceve solo una stringa HTML.

---

## 11. Config Layer

### `src/config/app_config.py`

Gestisce la configurazione applicativa.

Responsabilità:

- individuare la root del progetto
- leggere `config/settings.json`
- fornire configurazione di default
- unire configurazione utente e default
- risolvere path relativi al progetto

La root progetto viene calcolata da:

```python
PROJECT_ROOT = Path(__file__).resolve().parents[2]
```

perché il file si trova in:

```text
fpd-map/src/config/app_config.py
```

---

### `config/settings.json`

File modificabile dall'utente.

Contiene configurazioni per:

- centro mappa
- zoom iniziale
- basemap
- icona marker
- dimensioni icona
- anchor icona
- tool Leafmap

Esempio:

```json
{
    "map": {
        "center_lat": 41.90,
        "center_lon": 12.49,
        "zoom": 6,
        "basemap": "CartoDB.DarkMatter"
    },
    "marker": {
        "icon_path": "assets/icons/marker.svg",
        "icon_width": 32,
        "icon_height": 32,
        "icon_anchor_x": 16,
        "icon_anchor_y": 32,
        "popup_anchor_x": 0,
        "popup_anchor_y": -32
    },
    "tools": {
        "draw_control": true,
        "measure_control": true,
        "fullscreen_control": true,
        "zoom_control": true,
        "scale_control": true,
        "attribution_control": true,
        "minimap": true,
        "layer_control": true
    }
}
```

---

## 12. Assets

### `assets/icons/marker.svg`

Contiene l'icona personalizzata usata per i marker.

Il path viene configurato in:

```json
"icon_path": "assets/icons/marker.svg"
```

Formato consigliato:

```text
SVG
```

oppure:

```text
PNG trasparente
```

Nel caso di SVG è preferibile che:

- abbia `viewBox`
- non usi riferimenti esterni
- non dipenda da font esterni
- abbia dimensioni coerenti
- sia leggibile a 32x32 px

---

## 13. Gestione import

Con `main.py` nella root del progetto:

```text
fpd-map/main.py
```

gli import consigliati sono:

```python
from src.gui.main_windows import MainWindow
from src.models.marker_model import Marker
from src.config.app_config import load_config
```

Se invece `main.py` è dentro `src/`, gli import devono essere senza `src.`.

Per evitare confusione, la scelta consigliata è:

```text
main.py fuori da src/
```

---

## 14. Configurazione marker custom

Il marker viene configurato tramite:

```json
"marker": {
    "icon_path": "assets/icons/marker.svg",
    "icon_width": 32,
    "icon_height": 32,
    "icon_anchor_x": 16,
    "icon_anchor_y": 32,
    "popup_anchor_x": 0,
    "popup_anchor_y": -32
}
```

Per icona tipo pin:

```text
icon_anchor_x = metà larghezza
icon_anchor_y = altezza icona
```

Per icona centrata:

```text
icon_anchor_x = metà larghezza
icon_anchor_y = metà altezza
```

---

## 15. Tool mappa

I tool Leafmap attualmente previsti sono configurabili:

```json
"tools": {
    "draw_control": true,
    "measure_control": true,
    "fullscreen_control": true,
    "zoom_control": true,
    "scale_control": true,
    "attribution_control": true,
    "minimap": true,
    "layer_control": true
}
```

Il tool principale richiesto è:

```text
draw_control
```

che consente di disegnare geometrie, inclusi poligoni.

Nota:

I poligoni disegnati sulla mappa vivono lato HTML/JavaScript.
Per recuperarli in Python servirà in futuro un collegamento tramite `QWebChannel` o meccanismo equivalente.

---

## 16. Estensioni future

Possibili evoluzioni:

### Dati

- supporto GeoJSON
- supporto GPX
- supporto KML
- supporto shapefile
- supporto PostGIS

### Dominio

- `PolygonArea`
- `LineFeature`
- `GeoFeature`
- `Aircraft`
- `Radar`
- `Route`
- `Airspace`

### Mappa

- layer multipli
- heatmap
- styling marker per categoria
- filtri geografici
- ricerca marker
- zoom su marker selezionato

### GUI

- tabella attributi
- pannello layer
- pannello proprietà marker
- salvataggio layout dock
- tema chiaro/scuro
- workspace persistence

### GIS avanzato

- selezione marker dentro poligono
- esportazione geometrie
- conversione coordinate
- analisi spaziale
- integrazione QGIS/PyQGIS

---

## 17. Regole architetturali

### Regola 1

La GUI non deve parsare file.

Corretto:

```python
df = load_file(file_name)
```

Sbagliato:

```python
ET.parse(file_name)
```

Dentro `main_windows.py`.

---

### Regola 2

Il map manager non deve conoscere i DataFrame.

Corretto:

```python
create_map_html(markers)
```

Sbagliato:

```python
create_map_html(df)
```

---

### Regola 3

I loader non devono creare oggetti grafici.

Corretto:

```text
CSV/XML -> DataFrame
```

Sbagliato:

```text
CSV/XML -> folium.Marker
```

---

### Regola 4

Il dominio deve restare indipendente dal renderer.

Corretto:

```text
Marker model
```

Sbagliato:

```text
folium.Marker come oggetto dominio
```

---

### Regola 5

La configurazione utente deve stare fuori da `src`.

Corretto:

```text
config/settings.json
```

Sbagliato:

```text
src/config/settings.json
```

---

## 18. Stato attuale

Attualmente il progetto supporta:

- GUI desktop PySide6
- mappa Leafmap/Folium
- caricamento CSV
- caricamento XML AIXM 5.1 limitato a `DesignatedPoint`
- conversione dati in `Marker`
- icona marker personalizzata SVG
- configurazione via `settings.json`
- tool disegno poligoni
- log dock
- marker list dock

---

## 19. Decisioni architetturali aperte

Da decidere in futuro:

- se mantenere `main.py` fuori o dentro `src`
- come recuperare poligoni disegnati nella mappa
- se introdurre un model generico `GeoFeature`
- se introdurre persistenza progetto/workspace
- se usare un database spaziale
- se gestire layer multipli come entità dominio
```
