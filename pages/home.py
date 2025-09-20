from nicegui import ui
import os
from components.header import show_header
from pages.about import show_about_page
from pages.projects import show_projects_page


dark_background = '#1A1A2E'
light_background = ' #e9ecef'




# Link the CSS file
ui.add_head_html ('<link href="https://fonts.googleapis.com/css2?family=Lobster+Two:ital,wght@0,400;0,700;1,400;1,700&family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap" rel="stylesheet">')



@ui.page('/')

def show_home_page():
    show_header ()
    ui.dark_mode().enable()
    ui.query('body').style(f'background-color:{dark_background}')
    with ui.grid(columns=2).classes('bg-black/30 w-full h-full'):
        with ui.row().classes('justify-center w-[45rem] h-screen'):
            ui.image("assets/alexa_profile-01 (2).png").style('clip-path: polygon(0 0, 100% 0, 66% 53%, 100% 100%, 0 100%);')
        with ui.column().classes('items-center justify-center mr-30 '):    
            ui.label("Hello").classes('text-6xl')
            ui.label("I'm Alexandria").classes('text-6xl text-[#3b28cc] text-bold text-shadow-(color:[#3b28cc]  )')
            ui.label("A Web Developer").classes('text-6xl text-[#3b28cc] text-bold text-shadow-(color:[#3b28cc]  )')

            ui.button("Download CV").classes('mt-20 text-white bg-blue rounded').style('border-radius:30px width:100px')

    show_about_page()
    show_projects_page()
    
        