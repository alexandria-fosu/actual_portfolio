from nicegui import ui

def show_about_page():
    with ui.column().classes('w-full items-center mt-20 h-screen'):
        ui.label('About').classes('text-4xl font-bold text-gray-400')
        with ui.grid(columns=2).classes('gap-4 p-8 w-full'):
            with ui.card().classes('bg-gray-800 text-white p-6 rounded-lg hover:bg-gray-700 transition-colors duration-300'):
                ui.label('Professional Summary').classes('text-2xl font-bold text-gray-400')
                ui.label("I'm a recent graduate with a degree in Economics Education. I'm passionate about web development, economics, and education. I completed my National Service at the Food and Drugs Authority, where I gained valuable experience in the Inspectorate department.").classes('text-xl mt-2 text-gray-400')
                ui.label("I'm also passionate about creating innovative solutions to real-world problems.My goal is to leverage my skills and experience to secure a role in web development,where I can apply my knowledge of economics and education to drive innovation and growth.").classes('text-xl mt-2 text-gray-400')

            with ui.column().classes('items-center'):
                ui.image("assets/update 2.png").classes('w-[30rem] hover:bg-gray-700  transition-colors duration-300 gap-10').style('clip-path: circle(50% at 50% 50%);')   

        with ui.column():
            ui.label('Skills & Experience').classes('text-4xl font-bold text-gray-400')

        with ui.row().classes(''):
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/devicon--python (1).svg').classes('w-[120px] h-15 ')
                ui.label('Python').classes('text-lg font-semibold')
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/cib--github.svg').classes('w-[120px] h-15')
                ui.label('Github').classes('text-lg font-semibold')
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/logos--fastapi-icon.svg').classes('w-[120px] h-15')
                ui.label('API Integration').classes('text-lg font-semibold')
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/material-icon-theme--html.svg').classes('w-[120px] h-15')
                ui.label('HTML').classes('text-lg font-semibold')            
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/streamline-color--css-three.svg').classes('w-[120px] h-15')
                ui.label('CSS').classes('text-lg font-semibold')            
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/devicon--tailwindcss.svg').classes('w-[120px] h-15')
                ui.label(' Tailwind CSS').classes('text-lg font-semibold')            
            with ui.card().classes('bg-gray-800 text-white p-4 rounded-lg hover:bg-gray-700  transition-colors'):
                ui.image('assets/nicegui.png').classes('w-[105px] h-15')
                ui.label('Nicegui').classes('text-lg font-semibold')            
             