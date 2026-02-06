from flask import request
from flask_restful import Resource
from flask_jwt_extended import create_access_token
from app.models import User
from app.extensions import db
from app.utils.responses import success_response,error_response

class RegisterResource(Resource):
  def post(self):
    data=request.get_json()
    if User.query.filter_by(email=data['email']).first():
      return error_response("Email Already Exists",400)
    
    user=User(username=data['username'],email=data['email'])
    
    user.set_password(data['password'])
    db.session.add(user)
    
    db.session.commit()
    
    return success_response({'message':'user registered'},201)
  
  
class LoginResource(Resource):
  def post(self):
    data=request.get_json()
    user=User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
      return error_response('Invalid credentials',401)
    token=create_access_token(identity=str(user.id))
    return success_response({'access_token':token})
    