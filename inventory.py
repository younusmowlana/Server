import shutil

from flask_migrate import Migrate, MigrateCommand
from flask_script import Manager
from sqlalchemy.exc import SQLAlchemyError

from src.app import create_app, db

app = create_app()
migrate = Migrate(app=app, db=db)
manager = Manager(app=app)
manager.add_command('db', MigrateCommand)


@manager.command
def drop_all():
    """Drop the database and clear migrations"""

    try:
        db.drop_all()
        shutil.rmtree('migrations')
    except SQLAlchemyError as err:
        print("Database drop failed!")
        raise err


if __name__ == '__main__':
    manager.run()
