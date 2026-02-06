from flask import request
from flask_restful import Resource
from app.models import Task
from app.extensions import db
from app.utils.responses import success_response,error_response
from flask_jwt_extended import jwt_required,get_jwt_identity

class TaskListResource(Resource):
  @jwt_required()
  def get(self):
    user_id=int(get_jwt_identity())
    tasks=Task.query.filter_by(user_id=user_id).all()
    
    return success_response([{'id':t.id,'title':t.title,'status':t.status} for t in tasks])
  
  
  @jwt_required()
  def post(self):
    user_id=int(get_jwt_identity())
    data=request.get_json()
    
    task=Task(
      title=data['title'],
      description=data.get('description'),
      user_id=user_id
    )
    db.session.add(task)
    db.session.commit()
    
    return success_response({'message':'task created'},201)
  
class TaskResource(Resource):
  @jwt_required()
  def delete(self,task_id):
    user_id=int(get_jwt_identity())
    task=Task.query.filter_by(id=task_id,user_id=user_id).first()
    
    if not task:
      return error_response('Task not found',404)
    
    db.session.delete(task)
    db.session.commit()
    return success_response({'message':'Task deleted'})