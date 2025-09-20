from nicegui import ui
from components.header import show_header


dark_background = '#1A1A2E'
light_background = ' #e9ecef'

@ui.page( 'contact','/contact')
def show_contact_page():
    show_header()

    