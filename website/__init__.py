from flask import Flask,request
from flask_sqlalchemy import SQLAlchemy
from os import path,getenv
from flask_login import LoginManager
from dotenv import load_dotenv

load_dotenv()

db=SQLAlchemy()
DB_NAME="databse.db"


def create_app():
    app=Flask(__name__)
    app.config['SECRET_KEY']= getenv('SECRET_KEY', 'dev_secret') # Secret key for securing sessions, cookies, and CSRF protection
    app.config['SQLALCHEMY_DATABASE_URI']=f'sqlite:///{DB_NAME}' #'dev_secret' is a fallback in case .env is missing (so your app still runs locally).
    db.init_app(app)

    #now Register the blueprints
    from .views import myviews
    from .auth import myauth

    app.register_blueprint(myviews,url_prefix='/') # Registers the 'myviews' Blueprint with the app; all its routes use '/' as prefix
    app.register_blueprint(myauth,url_prefix='/')

    from .models import User,Note

    create_database(app)

    # --- Add request context for templates (for navbar active highlighting) ---
    @app.context_processor
    def inject_request():
        return dict(request=request)

    # now load the user if he/she login to the page not only safve into the database but load that user page
    login_manager=LoginManager()
    login_manager.login_view='authentication.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))



    return app

def create_database(app):
    if not path.exists('website/'+ DB_NAME):
        with app.app_context():  # <-- Fix 1: push app context
            db.create_all()      # <-- Fix 2: remove app=app
        print('Created Database!')




