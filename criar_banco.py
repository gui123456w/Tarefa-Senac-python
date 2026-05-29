from gerenciador import database, app
from gerenciador.models import *

with app.app_context():
    database.create_all()