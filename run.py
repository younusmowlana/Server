from src.app import create_app
from src.utils import appConfig

if __name__ == '__main__':
    app = create_app()
    # run app
    app.run()
