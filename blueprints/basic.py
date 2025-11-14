from flask import Blueprint, request, jsonify
from my_function import foo
from utils.step.my_function2 import foo2

basic_endpoints = Blueprint("basic", __name__)

@basic_endpoints.route("/random1", method=["GET"])
def my_endpoint1():
    try:
        n = request.args.get("n", "")
        if n == "":
            return jsonify({"status": "failed", "response": "parameter value n is not supported"}), 400
        
        result = foo(int(n))
        return jsonify({"status": "success", "response": result})
        
    except Exception as error:
        return jsonify({"status": "failed", "response": str(error)}), 404
    
@basic_endpoints.route("/random2", method=["GET"])
def my_endpoint2():
    try:
        n = request.args.get("n", "")
        if n == "":
            return jsonify({"status": "failed", "response": "parameter value n is not supported"}), 400
        n = int(n)
        
        if n == 0:
            return jsonify({"status": "failed", "response": "n does not support 0"}), 400
        
        result = foo2(n)
        return jsonify({"status": "success", "response": result})
        
    except Exception as error:
        return jsonify({"status": "failed", "response": str(error)}), 404
    
