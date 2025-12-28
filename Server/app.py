from flask import Flask, request, jsonify, make_response
from Semantic_Network_Triangle import kich_hoat,build_matrix_and_lists,kiem_tra_tamgiac
import json
app = Flask(__name__)

# store last received graph in memory

graph_listVar = []


# @app.route("/api/graph", methods=["GET"])
# def get_graphs():
#     if not graph_listVar:
#         return jsonify(
#             {
#                 "message":"No data in here"
                
#             }
#         )
    
#     return jsonify(graph_listVar)

# lấy đồ thị từ client và gửi lại  (index.js sends to /api/graph)
@app.route("/api/graph", methods=["POST", "OPTIONS"])
def receive_graph():
    
    if request.method == "OPTIONS":
       
        return make_response(("", 200))
    
    
    
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "No JSON payload received"}), 400
    
    if data not in graph_listVar:
        graph_listVar.append(data)
    
    
        return jsonify({
            "message": "Đã nhận dữ liệu thành công",
          #"received_data": data
        }), 200
    
    
    return jsonify({
        
        "message":"Dữ liệu bị trùng nên không thêm vào danh sách"
        
    }),300


# xử lý dữ liệu và post dưới dạng 
@app.route("/api/value-triangle",methods=["POST", "OPTIONS"])
def receive_VarableKnown():
    if request.method=="OPTIONS":
        return make_response(("",200))
    
    data=request.get_json(silent=True)
    if not data:
        return jsonify({"error": "No JSON payload received"}), 400
    
    
    lstVarableKnown=data["List"]
    isTriagle,mess=kiem_tra_tamgiac(lstVarableKnown)
    if not isTriagle:
        return jsonify({
            "message":mess
            
            
        }),400
    else:
        matrix,lstFormula,lstNameVarable=build_matrix_and_lists(graph_listVar)
        
        newMat,Active=kich_hoat(matrix,lstFormula,lstNameVarable,lstVarableKnown)
        
        
        
        return jsonify({
            "Matrix":newMat,
            "List_Active":Active
        }), 200
    
    




# add CORS headers to all responses to simplify local testing from frontend
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "GET, POST, OPTIONS"
    response.headers["Access-Control-Allow-Headers"] = "Content-Type"
    return response

if __name__ == "__main__":
    app.run(debug=True)