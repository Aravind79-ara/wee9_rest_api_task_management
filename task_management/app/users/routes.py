from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import User
from app.utils.responses import success_response

class UserResource(Resource):
   @jwt_required()
   def get(self):
     user = User.query.get(get_jwt_identity())
     return success_response({
           'id': user.id,
      'username': user.username,
        'email': user.email
})