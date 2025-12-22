import json, os
from flask import Flask, Response
from flask_cors import CORS
from flask_session import Session
from flask_mail import Mail
from applicationinsights.flask.ext import AppInsights
from src.utils import appConfig, endpoint, namespace
from .models import db, bcrypt


# from .routes.learn.document_route import document_api as learn_document_blueprint


def create_app():
    """
    app initialization
    """
    app = Flask(__name__)
    
    CORS(app)
    
    Session(app)

    global mail
    mail = Mail()

    with app.app_context():
        app.config.from_object(appConfig)
        
        bcrypt.init_app(app)
        
        db.init_app(app)

        app.config.update(
            MAIL_SERVER = os.getenv('MAIL_SERVER'),
            MAIL_PORT = os.getenv('MAIL_PORT'),
            MAIL_USE_TLS = os.getenv('MAIL_USE_TLS').lower() in ('true', '1', 't', 'y', 'yes'),
            MAIL_USE_SSL = os.getenv('MAIL_USE_SSL').lower() in ('true', '1', 't', 'y', 'yes'),
            MAIL_USERNAME = os.getenv('MAIL_USERNAME'),
            MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')
        )
        
        mail.init_app(app)
        
        #App Insights configuration
        app.config["APPINSIGHTS_INSTRUMENTATIONKEY"] = appConfig.APPINSIGHTS_INSTRUMENTATIONKEY
        app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = True
        appinsights = AppInsights(app)
        
        
        # app.register_blueprint(
        #     learn_document_blueprint, url_prefix=endpoint.LEARN_DOCUMENT_PREFIX
        # )



    @app.route("/", methods=["GET"])
    def index():
        return (
            "Congratulations!!! Inventory API is running successfully on " + appConfig.SERVER_IP + "!!!"
        )

    # force flushing application insights handler after each request
    @app.after_request
    def after_request(response):
        appinsights.flush()
        return response

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db.session.remove()

    return app


def getMail():
    return mail

def configure_mail_for_purpose(app, purpose):
    if purpose == namespace.MAIL_PURPOSES[0]:
        app.config.update(
            MAIL_USERNAME = os.getenv('REGISTRATION_MAIL_USERNAME'),
            MAIL_PASSWORD = os.getenv('REGISTRATION_MAIL_PASSWORD')
        )
    elif purpose == namespace.MAIL_PURPOSES[1]:
        app.config.update(
            MAIL_USERNAME = os.getenv('ENROLLMENT_MAIL_USERNAME'),
            MAIL_PASSWORD=os.getenv('ENROLLMENT_MAIL_PASSWORD')
        ) 
    elif purpose == namespace.MAIL_PURPOSES[2]:
        app.config.update(
            MAIL_USERNAME = os.getenv('SUBSCRIPTION_MAIL_USERNAME'),
            MAIL_PASSWORD = os.getenv('SUBSCRIPTION_MAIL_PASSWORD')
        )  
    elif purpose == namespace.MAIL_PURPOSES[3]:
        app.config.update(
            MAIL_USERNAME = os.getenv('EXAM_MAIL_USERNAME'),
            MAIL_PASSWORD = os.getenv('EXAM_MAIL_PASSWORD')
        )  
    else:  
        app.config.update(
            MAIL_USERNAME = os.getenv('MAIL_USERNAME'),
            MAIL_PASSWORD = os.getenv('MAIL_PASSWORD')
        )
    mail.init_app(app)

def response(res, status_code):
    return Response(
        mimetype="application/json", response=json.dumps(res), status=status_code
    )