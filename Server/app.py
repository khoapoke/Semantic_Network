from flask import Flask, request, jsonify, make_response
from Semantic_Network_Triangle import kich_hoat, build_matrix_and_lists, kiem_tra_tamgiac
from Semantic_Network_Quadrilateral import kiem_tra_tugiac
import json

app = Flask(__name__)

# Store current network data
current_network = {
    "type": None,
    "data": None
}

# Pre-defined network data
TRIANGLE_DATA = [{
    "listVar": [
        "alpha_tri", "beta_tri", "delta_tri",
        "a_tri", "b_tri", "c_tri",
        "p_tri", "s_tri",
        "ha_tri", "hb_tri", "hc_tri"
    ],
    "result": {
        "r1": {"Calcu": "alpha_tri + beta_tri + delta_tri - pi=0", "List": ["alpha_tri", "beta_tri", "delta_tri"]},
        "r2": {"Calcu": "a_tri/sin(alpha_tri)=b_tri/sin(beta_tri)", "List": ["a_tri", "alpha_tri", "b_tri", "beta_tri"]},
        "r3": {"Calcu": "b_tri/sin(beta_tri)=c_tri/sin(delta_tri)", "List": ["b_tri", "beta_tri", "c_tri", "delta_tri"]},
        "r4": {"Calcu": "p_tri=(a_tri+b_tri+c_tri)/2", "List": ["p_tri", "a_tri", "b_tri", "c_tri"]},
        "r5": {"Calcu": "s_tri=sqrt(p_tri*(p_tri-a_tri)*(p_tri-b_tri)*(p_tri-c_tri))", "List": ["s_tri", "p_tri", "a_tri", "b_tri", "c_tri"]},
        "r6": {"Calcu": "s_tri=(ha_tri*a_tri)/2", "List": ["s_tri", "ha_tri", "a_tri"]},
        "r7": {"Calcu": "s_tri=(hb_tri*b_tri)/2", "List": ["s_tri", "hb_tri", "b_tri"]},
        "r8": {"Calcu": "s_tri=(hc_tri*c_tri)/2", "List": ["s_tri", "hc_tri", "c_tri"]}
    }
}]

QUADRILATERAL_DATA = [{
    "listVar": [
        "alpha_qua", "beta_qua", "delta_qua", "gamma_qua",
        "a_qua", "b_qua", "c_qua", "d_qua",
        "p_qua", "s_qua",
        "d1_qua", "d2_qua"
    ],
    "result": {
        "r1": {"Calcu": "alpha_qua + beta_qua + delta_qua + gamma_qua- 2*pi=0", "List": ["alpha_qua", "beta_qua", "delta_qua", "gamma_qua"]},
        "r2": {"Calcu": "p_qua=(a_qua+b_qua+c_qua+d_qua)/2", "List": ["a_qua", "b_qua", "c_qua", "d_qua", "p_qua"]},
        "r3": {"Calcu": "s_qua=sqrt((p_qua-a_qua)*(p_qua-b_qua)*(p_qua-c_qua)*(p_qua-d_qua) - a_qua*b_qua*c_qua*d_qua*pow(cos((alpha_qua+delta_qua)/2),2))", "List": ["alpha_qua", "delta_qua", "a_qua", "b_qua", "c_qua", "d_qua", "p_qua", "s_qua"]},
        "r4": {"Calcu": "s_qua=sqrt((p_qua-a_qua)*(p_qua-b_qua)*(p_qua-c_qua)*(p_qua-d_qua) - a_qua*b_qua*c_qua*d_qua*pow(cos((beta_qua+gamma_qua)/2),2))", "List": ["beta_qua", "gamma_qua", "a_qua", "b_qua", "c_qua", "d_qua", "p_qua", "s_qua"]},
        "r5": {"Calcu": "d1_qua=sqrt(pow(a_qua,2)+pow(d_qua,2)-2*a_qua*d_qua*cos(alpha_qua))", "List": ["d1_qua", "a_qua", "d_qua", "alpha_qua"]},
        "r6": {"Calcu": "d1_qua=sqrt(pow(b_qua,2)+pow(c_qua,2)-2*b_qua*c_qua*cos(delta_qua))", "List": ["d1_qua", "b_qua", "c_qua", "delta_qua"]},
        "r7": {"Calcu": "d2_qua=sqrt(pow(a_qua,2)+pow(b_qua,2)-2*a_qua*b_qua*cos(beta_qua))", "List": ["d2_qua", "a_qua", "b_qua", "beta_qua"]},
        "r8": {"Calcu": "d2_qua=sqrt(pow(d_qua,2)+pow(c_qua,2)-2*d_qua*c_qua*cos(gamma_qua))", "List": ["d2_qua", "d_qua", "c_qua", "gamma_qua"]}
    }
}]


# Receive network type selection from client
@app.route("/api/network", methods=["POST", "OPTIONS"])
def receive_network():
    if request.method == "OPTIONS":
        return make_response(("", 200))
    
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "No JSON payload received"}), 400
    
    network_type = data.get("type")
    current_network["type"] = network_type
    
    if network_type == "triangle":
        current_network["data"] = TRIANGLE_DATA
    elif network_type == "quadrilateral":
        current_network["data"] = QUADRILATERAL_DATA
    else:
        return jsonify({"error": "Unknown network type"}), 400
    
    return jsonify({
        "message": f"Đã chọn mạng ngữ nghĩa: {network_type}",
        "type": network_type
    }), 200


# Process triangle values
@app.route("/api/value-triangle", methods=["POST", "OPTIONS"])
def receive_triangle_values():
    if request.method == "OPTIONS":
        return make_response(("", 200))
    
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "No JSON payload received"}), 400
    
    lstVarableKnown = data["List"]
    
    # Validate triangle data
    isTriangle, mess = kiem_tra_tamgiac(lstVarableKnown)
    if not isTriangle:
        return jsonify({"message": mess}), 400
    
    # Build matrix and calculate
    matrix, lstFormula, lstNameVarable = build_matrix_and_lists(TRIANGLE_DATA)
    newMat, Active = kich_hoat(matrix, lstFormula, lstNameVarable, lstVarableKnown)
    
    return jsonify({
        "Matrix": newMat,
        "List_Active": Active
    }), 200


# Process quadrilateral values
@app.route("/api/value-quadrilateral", methods=["POST", "OPTIONS"])
def receive_quadrilateral_values():
    if request.method == "OPTIONS":
        return make_response(("", 200))
    
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "No JSON payload received"}), 400
    
    lstVarableKnown = data["List"]
    
    # Validate quadrilateral data
    isQuadrilateral, mess = kiem_tra_tugiac(lstVarableKnown)
    if not isQuadrilateral:
        return jsonify({"message": mess}), 400
    
    # Build matrix and calculate
    matrix, lstFormula, lstNameVarable = build_matrix_and_lists(QUADRILATERAL_DATA)
    newMat, Active = kich_hoat(matrix, lstFormula, lstNameVarable, lstVarableKnown)
    
    return jsonify({
        "Matrix": newMat,
        "List_Active": Active
    }), 200


# Add CORS headers to all responses
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response


if __name__ == "__main__":
    app.run(debug=True)