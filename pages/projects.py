from nicegui import ui

def show_projects_page():
    with ui.column().classes('mt-40 items-center justify-center'):
        ui.label("portfolio").classes('text-4xl font-bold text-gray-400 itens-center')
    with ui.column().classes('w-screen h-screen'):
        with ui.grid(columns=2).classes('gap-4 p-8 w-full'):
            with ui.card().classes('bg-gray-800 text-white p-6 rounded-lg hover:bg-gray-700 transition-colors duration-300'):
                ui.image("assets/port html.png").classes('w-full')
            with ui.column().classes('items-center mt-10'):
                ui.label('Personal Project').classes('text-2xl font-bold text-gray-400')
                ui.label("Portfolio Website").classes('text-6xl font-bold text-gray-400')
                with ui.column().classes('mt-[30px] items-center'):    
                    ui.label("developed this portfolio website to showcase ").classes('text-xl')
                    ui.label('my front-end development skills using clean, semantic HTML and modern CSS.').classes('text-xl')
                
                ui.button(icon='visibility', on_click=lambda: ui.navigate.to('https://github.com/alexandria-fosu/my_portfolio_website')).classes('text-green-400 text-4xl mt-auto bg-transparent hover:bg-glow transition-colors duration-300')  


        with ui.grid(columns=2).classes('gap-4 p-8 w-full'):
            with ui.column().classes('items-center mt-10'):
                ui.label('Personal Project').classes('text-2xl font-bold text-gray-400')
                ui.label("Restaurant Template").classes('text-6xl font-bold text-gray-400')
                with ui.column().classes('mt-[30px] items-center'):    
                    ui.label("developed this restaurant template to showcase ").classes('text-xl')
                    ui.label('my front-end development skills using Nicegui,Tailwind css,CSS and Quaser').classes('text-xl')
                
                ui.button(icon='visibility', on_click=lambda: ui.navigate.to('https://github.com/alexandria-fosu/Afia')).classes('text-green-400 text-4xl mt-auto bg-transparent hover:bg-glow transition-colors duration-300')    
            with ui.card().classes('bg-gray-800 text-white p-6 rounded-lg hover:bg-gray-700 transition-colors duration-300'):
                ui.image("assets/Screenshot 2025-09-19 164241.png").classes('w-full')
        
        with ui.grid(columns=2).classes('gap-5 p-8 w-full'):
            with ui.card().classes('bg-gray-800 text-white p-6 rounded-lg hover:bg-gray-700 transition-colors duration-300 items-center'):
                ui.image("assets/Screenshot 2025-09-19 164555.png").classes('w-full')
            with ui.column().classes('items-center mt-10'):
                ui.label('Group Project').classes('text-2xl font-bold text-gray-400')
                ui.label("Advertisement Website").classes('text-6xl font-bold text-gray-400')
                with ui.column().classes('mt-[30px] items-center'):    
                    ui.label(" Contributed to the development this advertisement manager website to showcase ").classes('text-xl')
                    ui.label('my front-end development skills using Nicegui,').classes('text-xl')
                    ui.label('Tailwind css,CSS, Quaser and API integrtion').classes('text-xl')
                ui.button(icon='visibility', on_click=lambda: ui.navigate.to('https://github.com/RAAAEL-CODE/Advertisement_manager')).classes('text-green-400 text-4xl mt-auto bg-transparent hover:bg-glow transition-colors duration-300')  

        with ui.column().classes('items-center mt-20 h-screen justify center ml-60'):
            ui.label('Contact Me').classes('text-4xl font-bold text-gray-400')
            with ui.grid(columns=2).classes('w-full gap-4'):
                ui.input(label="Your Name *").props('filled').classes('w-[600px] bg-gray-800 text-white rounded-lg')
                ui.input(label="Your Email *").props('filled').classes('w-[600px] bg-gray-800 text-white rounded-lg')
                    
            with ui.grid(columns=2).classes('w-full gap-4'):
                ui.input(label="Phone Number *").props('filled').classes('w-[600px] bg-gray-800 text-white rounded-lg')
                ui.input(label="Subject *").props('filled').classes('w-full bg-gray-800 text-white rounded-lg')

            ui.textarea(label="Write message *").props('filled').classes('w-full bg-gray-800 text-white rounded-lg')
                    
            ui.button('Send Us Message', color='blue-500').classes('text-black w-full rounded-lg mt-4')


