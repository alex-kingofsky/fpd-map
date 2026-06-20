# =========================================================
# IMPORT DEL PACCHETTO PySide Necessario
# =========================================================
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFileDialog,
    QMessageBox,
    QListWidget,
    QTextEdit,
    QDockWidget
)
from PySide6.QtGui import QAction
from PySide6.QtWebEngineWidgets import QWebEngineView

# =========================================================
# IMPORT DAL MIO PROGRAMMA
# =========================================================
from src.loaders.loader_factory import load_file
from src.services.dataframe_service import dataframe_to_markers
from src.map.map_manager import create_map_html


class MainWindow(QMainWindow):
    # =========================================================
    # INIT
    # =========================================================
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GIS Map Viewer")
        self.resize(1400, 800)
        # dataframe corrente. Settato su None poi verrà creato tramite funzione apposita
        self.df = None
        self.markers = []
        # browser mappa per creare la mappa
        self.browser = QWebEngineView()
        # widget centrale
        self.setCentralWidget(self.browser)
        # crea dock
        self.create_left_dock()
        self.create_right_dock()
        self.create_bottom_dock()
        # dimensioni iniziali del widget log
        self.resizeDocks([self.bottom_dock], [100], Qt.Orientation.Vertical)
        # crea menu
        self.create_menu()
        # mappa iniziale
        self.reload_map()
    # =========================================================
    # MENU
    # =========================================================
    def create_menu(self):
        menubar = self.menuBar()
        # TASTO FILE DEL MENU
        file_menu = menubar.addMenu("File")
        
        open_action = QAction("Apri File", self)
        open_action.triggered.connect(self.load_data)
        
        exit_action = QAction("Esci", self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(open_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        # TASTO VIEW DEL MENU
        view_menu = menubar.addMenu("View")

        view_menu.addAction(self.left_dock.toggleViewAction())
        view_menu.addAction(self.right_dock.toggleViewAction())
        view_menu.addAction(self.bottom_dock.toggleViewAction())

    # =========================================================
    # LEFT DOCK
    # =========================================================

    def create_left_dock(self):
        self.left_dock = QDockWidget("Strumenti", self)
        self.left_dock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea |Qt.DockWidgetArea.RightDockWidgetArea)

        dock_widget = QWidget()
        layout = QVBoxLayout()
        title = QLabel("IMPORT FILE")
        title.setStyleSheet("""
            font-size: 16px;
            font-weight: bold;
        """)

        btn_open = QPushButton( "Apri CSV/XML")
        btn_open.clicked.connect(self.load_data)

        btn_reload = QPushButton("Ricarica Mappa")
        btn_reload.clicked.connect(self.reload_map)

        layout.addWidget(title)
        layout.addSpacing(10)
        layout.addWidget(btn_open)
        layout.addWidget(btn_reload)
        layout.addStretch()

        dock_widget.setLayout(layout)

        self.left_dock.setWidget(dock_widget)
        self.addDockWidget(Qt.DockWidgetArea.LeftDockWidgetArea,self.left_dock)

    # =========================================================
    # RIGHT DOCK
    # =========================================================

    def create_right_dock(self):
        self.right_dock = QDockWidget("Marker", self)
        self.right_dock.setAllowedAreas(Qt.DockWidgetArea.LeftDockWidgetArea |Qt.DockWidgetArea.RightDockWidgetArea)

        self.marker_list = QListWidget()
        self.marker_list.itemClicked.connect(self.marker_selected)

        self.right_dock.setWidget(self.marker_list)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, self.right_dock)

    # =========================================================
    # BOTTOM DOCK
    # =========================================================

    def create_bottom_dock(self):
        self.bottom_dock = QDockWidget("Log", self)
        self.bottom_dock.setAllowedAreas(Qt.DockWidgetArea.BottomDockWidgetArea)

        self.log_widget = QTextEdit()
        self.log_widget.setReadOnly(True)

        self.bottom_dock.setWidget(self.log_widget)

        self.addDockWidget(Qt.DockWidgetArea.BottomDockWidgetArea, self.bottom_dock)

    # =========================================================
    # LOAD DATA
    # =========================================================

    def load_data(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self,
            "Apri File",
            "",
            "Supported Files (*.csv *.xml)"
        )

        if not file_name:
            return
        try:
            # loader factory
            df = load_file(file_name)
            # validation
            self.markers = dataframe_to_markers(df)
            # salva dataframe
            self.df = df
            # aggiorna UI
            self.update_marker_list()
            self.reload_map()
            self.log(f"Caricati {len(self.markers)} marker")

        except Exception as e:
            QMessageBox.critical(self, "Errore", str(e))
            self.log(f"[ERRORE] {str(e)}")

    # =========================================================
    # UPDATE MARKER LIST
    # =========================================================

    def update_marker_list(self):

        self.marker_list.clear()

        if not self.markers:
            return

        for marker in self.markers:

            self.marker_list.addItem(
                marker.nome
            )


    # =========================================================
    # MARKER SELECTED
    # =========================================================

    def marker_selected(self, item):

        marker_name = item.text()

        self.log(
            f"Marker selezionato: {marker_name}"
        )

    # =========================================================
    # RELOAD MAP
    # =========================================================

    def reload_map(self):

        html = create_map_html(self.markers)
        self.browser.setHtml(html)
        self.log("Mappa aggiornata")

    # =========================================================
    # LOG
    # =========================================================

    def log(self, message):

        self.log_widget.append(message)

    # =========================================================
    # CLOSE EVENT
    # =========================================================

    def closeEvent(self, event):

        self.log("Chiusura applicazione")
        event.accept()
