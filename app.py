from flask import Flask
from config import config
from flask import redirect, url_for

def create_app(config_name='development'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    # Fix SQLite path resolution issue (Windows relative path bug)
    import os
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(app.instance_path, 'bloggersdesk.db')}"

    from models import db, login_manager, migrate

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    migrate.init_app(app, db)

# Tables managed by Flask-Migrate

    from routes.auth import auth_bp
    app.register_blueprint(auth_bp)

    from routes.blog import blog_bp
    app.register_blueprint(blog_bp)

    from routes.admin import admin_bp
    app.register_blueprint(admin_bp, url_prefix='/admin')

    @app.route('/')
    def index():
        return redirect(url_for('blog.index'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

