from datetime import datetime

def greet(name):
    return f"Halo, {name}!"

def get_current_time():
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")
