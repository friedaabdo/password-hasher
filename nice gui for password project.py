# Importing the module 
from nicegui import ui
import bcrypt
import hashlib

# pass the text
ui.label('Welcome to Password Hasher! Please create your username and password below:')

user_database = [{'username_db': 'chris', 'hashed_pw_db': '$2b$12$3dxJeZdBA.xFYFSSGMrzD.HnPgrBUgv2fzxBvg3RjGMMSWWeI69QO'}]
username_input:str
password_input:str

ui.input(label='Text', placeholder='start typing',
         on_change=lambda e: result.set_text('you typed: ' + e.value),
         validation={'Input too long': lambda value: len(value) < 20})
result = ui.label()


ui.button('Click me!', on_click=lambda: ui.notify('You clicked me!'))



# run it
ui.run()