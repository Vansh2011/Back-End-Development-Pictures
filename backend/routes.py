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
    return jsonify(data), 200

######################################################################
# GET A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["GET"])
def get_picture_by_id(id):
    # Find the picture with the given id
    for picture in data:
        if picture.get('id') == id:
            return jsonify(picture), 200
    
    # If picture not found, return 404
    return {"message": "picture not found"}, 404


######################################################################
# CREATE A PICTURE
######################################################################
@app.route("/picture", methods=["POST"])
def create_picture():
    # Extract picture data from request body
    picture = request.json
    
    # Check if picture with this id already exists
    for existing_picture in data:
        if existing_picture.get('id') == picture.get('id'):
            return {"Message": f"picture with id {picture['id']} already present"}, 302
    
    # Append the new picture to data list
    data.append(picture)
    return jsonify(picture), 201

######################################################################
# UPDATE A PICTURE
######################################################################


@app.route("/picture/<int:id>", methods=["PUT"])
def update_picture(id):
    # Extract picture data from request body
    picture_data = request.json
    
    # Find the picture in the data list
    for picture in data:
        if picture.get('id') == id:
            # Update the picture with incoming request data
            picture.update(picture_data)
            return jsonify(picture), 200
    
    # If picture does not exist, return 404
    return {"message": "picture not found"}, 404

######################################################################
# DELETE A PICTURE
######################################################################
@app.route("/picture/<int:id>", methods=["DELETE"])
def delete_picture(id):
    # Find the picture by id
    for picture in data:
        if picture.get('id') == id:
            # Delete the picture from the list
            data.remove(picture)
            return '', 204
    
    # If picture does not exist, return 404
    return {"message": "picture not found"}, 404