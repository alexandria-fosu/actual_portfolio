from nicegui import ui

def show_header():
    with ui.header().classes('w-full items-center justify-between bg-gray-900 text-white p-4'):
        ui.label('Alexa').classes('text-2xl font-bold')
        with ui.row().classes('gap-4'):
            ui.link('Home', '/').classes('text-white hover:text-gray-400')
            ui.link('About', '/').classes('text-white hover:text-gray-400')
            ui.link('Projects', '/').classes('text-white hover:text-gray-400')
            ui.link('Blogs', '/').classes('text-white hover:text-gray-400')
            ui.link('Contact', '/contact').classes('text-white hover:text-gray-400')
            # Add other links as needed
        ui.button('LET\'S TALK').classes('bg-blue-500 text-white')
