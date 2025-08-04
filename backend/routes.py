from . import app
import os
import json
from flask import jsonify, request, make_response, abort, url_for  # noqa; F401

SITE_ROOT = os.path.realpath(os.path.dirname(__file__))
json_url = os.path.join(SITE_ROOT, "data", "pictures.json")
data: list = json.load(open(json_url))

######################################################################
# RETURN HEALTH OF THE APP
######################################################################


@app.route("/health")
def health():
    return jsonify(dict(status="OK")), 200

######################################################################
# COUNT THE NUMBER OF PICTURES
######################################################################


@app.route("/count")
def count():
    """return length of data"""
    if data:
        return jsonify(length=len(data)), 200

    return {"message": "Internal server error"}, 500


######################################################################
# GET ALL PICTURES
######################################################################
@app.route("/picture", methods=["GET"])
def get_pictures():
    """return pictures"""
    if data:
        return jsonify(data), 200
    
    return {"message": "Internal server error"}, 500

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    """return a picture"""
    if data:
        result = next((item for item in data if item["id"] == id), None)
        if result == None:
            return {"message": "Not found"}, 404
        return result, 200


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    picture = request.get_json()
    if picture:
        result = next((item for item in data if item["id"] == picture["id"]), None)
        if result == None:
            data.append(picture)
            return picture, 201
        else:
            return {"Message": f"picture with id {picture['id']} already present"}, 302
    else:
        return {"error": "Invalid JSON body"}, 400        
######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    picture = request.get_json()
    if not picture:
        return {"error": "Invalid JSON body"}, 400

    for i, item in enumerate(data):
        if item["id"] == id:
            data[i] = picture  # Replace existing picture data
            return {"message": f"Picture with id {id} updated successfully"}, 200

    return {"message": "picture not found"}, 404 
######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    result = next((item for item in data if item["id"] == id), None)
    if result == None:
        return {"message": "picture not found"}, 404
    else:
        data.remove(result)
        return {"message": f"Picture deleted successfully"}, 204
         
