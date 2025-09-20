from nicegui import ui,app
from pages.home import *


app.add_static_files('/assets', 'assets')





ui.run()