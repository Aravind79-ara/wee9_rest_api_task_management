from flask import Flask
from flask_restful import Api
from app.extensions import db,jwt,limiter
from config import Config

def create_app():
  app=Flask(__name__)
  app.config.from_object(Config)
  
  db.init_app(app)
  jwt.init_app(app)
  limiter.init_app(app)
  
  api =Api(app)
  
  from app.auth.routes import RegisterResource,LoginResource
  from app.tasks.routes import TaskListResource,TaskResource
  from app.users.routes import UserResource
  
  api.add_resource(RegisterResource,'/api/auth/register')
  api.add_resource(LoginResource,'/api/auth/login')
  api.add_resource(TaskListResource,'/api/tasks')
  api.add_resource(TaskResource,'/api/tasks/<int:task_id>')
  api.add_resource(UserResource,'/api/users/me')
  
  with app.app_context():
    db.create_all()
  @app.route('/')
  def index():
    return{"message":"Task Management API is Running"} 
  return app  