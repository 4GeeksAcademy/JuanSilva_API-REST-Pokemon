import os
from flask_admin import Admin
from models import db, User, Pokemon, Item, Favorito
from flask_admin.contrib.sqla import ModelView


def setup_admin(app):
    app.secret_key = os.environ.get('FLASK_APP_KEY', 'sample key')
    app.config['FLASK_ADMIN_SWATCH'] = 'cerulean'
    admin = Admin(app, name='4Geeks Admin', template_mode='bootstrap3')

    # Add your models here, for example this is how we add a the User model to the admin
    admin.add_view(ModelView(User, db.session,
                   name='Usuarios', endpoint='admin_users'))
    admin.add_view(ModelView(Pokemon, db.session,
                   name='Pokemon', endpoint='admin_pokemon'))
    admin.add_view(ModelView(Item, db.session,
                   name='Items', endpoint='admin_items'))
    admin.add_view(ModelView(Favorito, db.session,
                   name='Favoritos', endpoint='admin_favoritos'))

    # You can duplicate that line to add mew models
    # admin.add_view(ModelView(YourModelName, db.session))
