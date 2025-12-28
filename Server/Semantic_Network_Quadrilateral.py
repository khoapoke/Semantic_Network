import math
from Semantic_Network import *
# hình tứ giác :quadrilateral

# alpha_qua + beta_qua + delta_qua + gamma_qua- 2*pi=0
# p_qua=(a_qua+b_qua+c_qua+d_qua)/2
# s_qua=sqrt((p_qua-a_qua)*(p_qua-b_qua)*(p_qua-c_qua)*(p_qua-d_qua) - a_qua*b_qua*c_qua*d_qua*pow(cos((alpha_qua+delta_qua)/2),2))
# s_qua=sqrt((p_qua-a_qua)*(p_qua-b_qua)*(p_qua-c_qua)*(p_qua-d_qua) - a_qua*b_qua*c_qua*d_qua*pow(cos((beta_qua+gamma_qua)/2),2))
# d1_qua=sqrt(pow(a_qua,2)+pow(d_qua,2)-2*a_qua*d_qua*cos(alpha_qua))
# d1_qua=sqrt(pow(b_qua,2)+pow(c_qua,2)-2*b_qua*c_qua*cos(delta_qua))
# d2_qua=sqrt(pow(a_qua,2)+pow(b_qua,2)-2*a_qua*b_qua*cos(beta_qua))
# d2_qua=sqrt(pow(d_qua,2)+pow(c_qua,2)-2*d_qua*c_qua*cos(gamma_qua))


data=[
  {
    "listVar": [   # danh sách biến( yếu tố trong công thức )
      "alpha_qua",
      "beta_qua",
      "delta_qua",
      "gamma_qua",
      "a_qua",
      "b_qua",
      "c_qua",
      "d_qua",
      "p_qua",
      "s_qua",
      "d1_qua",
      "d2_qua"
    ],
    "result": {     # cấu trúc result này đã được xử lý thể giống ở dưới được gửi từ client( danh sách công thúc)
      "r1": {
        "Calcu": "alpha_qua + beta_qua + delta_qua + gamma_qua- 2*pi=0",
        "List": ["alpha_qua", "beta_qua", "delta_qua","gamma_qua"]
      },
      "r2": {
        "Calcu": "p_qua=(a_qua+b_qua+c_qua+d_qua)/2",
        "List": ["a_qua", "b_qua", "c_qua","d_qua","p_qua"]
      },
      "r3": {
        "Calcu": "s_qua=sqrt((p_qua-a_qua)*(p_qua-b_qua)*(p_qua-c_qua)*(p_qua-d_qua) - a_qua*b_qua*c_qua*d_qua*pow(cos((alpha_qua+delta_qua)/2),2))",
        "List": ["alpha_qua","delta_qua","a_qua","b_qua","c_qua","d_qua","p_qua","s_qua"]
      }, 
      "r4": {
       "Calcu": "s_qua=sqrt((p_qua-a_qua)*(p_qua-b_qua)*(p_qua-c_qua)*(p_qua-d_qua) - a_qua*b_qua*c_qua*d_qua*pow(cos((beta_qua+gamma_qua)/2),2))",
        "List": ["beta_qua","gamma_qua","a_qua","b_qua","c_qua","d_qua","p_qua","s_qua"]
      },
      "r5": {
        "Calcu": "d1_qua=sqrt(pow(a_qua,2)+pow(d_qua,2)-2*a_qua*d_qua*cos(alpha_qua))",
        "List": ["d1_qua", "a_qua", "d_qua", "alpha_qua"]
      },
      "r6": {
         "Calcu": "d1_qua=sqrt(pow(b_qua,2)+pow(c_qua,2)-2*b_qua*c_qua*cos(delta_qua))",
        "List": ["d1_qua", "b_qua", "c_qua", "delta_qua"]
      },
      "r7": {
         "Calcu": "d2_qua=sqrt(pow(a_qua,2)+pow(b_qua,2)-2*a_qua*b_qua*cos(beta_qua))",
        "List": ["d2_qua", "a_qua", "b_qua", "beta_qua"]
      },
      "r8": {
         "Calcu": "d2_qua=sqrt(pow(d_qua,2)+pow(c_qua,2)-2*d_qua*c_qua*cos(gamma_qua))",
        "List": ["d2_qua", "d_qua", "c_qua", "gamma_qua"]
      }
    }
  }
]



lstVarableKnown=[
    #{"id":0,"name":"alpha_qua","value":90},
    {"id":1,"name":"beta_qua","value":30},
    {"id":2,"name":"delta_qua","value":90},
    {"id":3,"name":"gamma_qua","value":90},
    {"id":4,"name":"a_qua","value":20},
    #{"id":5,"name":"b_qua","value":200}, #c=45.48
    {"id":6,"name":"c_qua","value":20},
    {"id":7,"name":"d_qua","value":200}
    #{"id":10,"name":"d1_qua","value":90},
    
]



def kiem_tra_tugiac(lstVarableKnown):
    kv = {v["name"]: v["value"] for v in lstVarableKnown}
    eps = 1e-4 
    pi = math.pi

    # 1. Kiểm tra giá trị dương (Cạnh, Góc, Diện tích, Đường chéo phải > 0)
    for k, v in kv.items():
        if v <= 0: return False, f"Biến {k} phải lớn hơn 0."

    # 2. Kiểm tra Góc (Giả sử đơn vị là độ để giống hàm tam giác của bạn)
    # Nếu dùng Radian, hãy thay 360 bằng 2*pi và 180 bằng pi
    angles = [kv.get(x) for x in ["alpha_qua", "beta_qua", "gamma_qua", "delta_qua"] if x in kv]
    for ang_name in ["alpha_qua", "beta_qua", "gamma_qua", "delta_qua"]:
        if ang_name in kv and kv[ang_name] >= 180:
            return False, f"Góc {ang_name} không thể >= 180° (phải là tứ giác lồi)."
            
    if len(angles) == 4 and abs(sum(angles) - 360) > eps:
        return False, "Tổng 4 góc không bằng 360°."
    if len(angles) < 4 and sum(angles) >= 360:
        return False, "Tổng các góc đã biết vượt quá hoặc bằng 360°."

    # 3. Bất đẳng thức cạnh (Cực kỳ quan trọng để không bị cạnh âm)
    # Một cạnh phải nhỏ hơn tổng 3 cạnh còn lại
    sides = [kv.get(x) for x in ["a_qua", "b_qua", "c_qua", "d_qua"] if x in kv]
    if len(sides) == 4:
        a, b, c, d = sides
        if a >= b + c + d - eps: return False, "Cạnh a quá lớn, không thể khép kín tứ giác."
        if b >= a + c + d - eps: return False, "Cạnh b quá lớn, không thể khép kín tứ giác."
        if c >= a + b + d - eps: return False, "Cạnh c quá lớn, không thể khép kín tứ giác."
        if d >= a + b + c - eps: return False, "Cạnh d quá lớn, không thể khép kín tứ giác."

    # 4. Kiểm tra mâu thuẫn giữa Cạnh, Góc và Đường chéo (Định luật Cosin)
    # d1 nối đỉnh góc alpha
    if all(x in kv for x in ["d1_qua", "a_qua", "d_qua", "alpha_qua"]):
        d1_c5 = math.sqrt(kv["a_qua"]**2 + kv["d_qua"]**2 - 2*kv["a_qua"]*kv["d_qua"]*math.cos(math.radians(kv["alpha_qua"])))
        if abs(kv["d1_qua"] - d1_c5) > 0.1:
            return False, "Mâu thuẫn: d1 không khớp với cạnh a, d và góc alpha (r5)."

    # d1 cũng phải khớp với phía bên kia (b, c và góc delta)
    if all(x in kv for x in ["d1_qua", "b_qua", "c_qua", "delta_qua"]):
        d1_c6 = math.sqrt(kv["b_qua"]**2 + kv["c_qua"]**2 - 2*kv["b_qua"]*kv["c_qua"]*math.cos(math.radians(kv["delta_qua"])))
        if abs(kv["d1_qua"] - d1_c6) > 0.1:
            return False, "Mâu thuẫn: d1 không khớp với cạnh b, c và góc delta (r6)."

    
    # d2 nối đỉnh góc beta
    if all(x in kv for x in ["d2_qua", "a_qua", "b_qua", "beta_qua"]):
        d2_c7 = math.sqrt(kv["a_qua"]**2 + kv["b_qua"]**2 - 2*kv["a_qua"]*kv["b_qua"]*math.cos(math.radians(kv["beta_qua"])))
        if abs(kv["d2_qua"] - d2_c7) > 0.1:
            return False, "Mâu thuẫn: d2 không khớp với cạnh a, b và góc beta (r7)."

    # d2 cũng phải khớp với phía bên kia (d, c và góc gamma)
    if all(x in kv for x in ["d2_qua", "d_qua", "c_qua", "gamma_qua"]):
        d2_c8 = math.sqrt(kv["d_qua"]**2 + kv["c_qua"]**2 - 2*kv["d_qua"]*kv["c_qua"]*math.cos(math.radians(kv["gamma_qua"])))
        if abs(kv["d2_qua"] - d2_c8) > 0.1:
            return False, "Mâu thuẫn: d2 không khớp với cạnh d, c và góc gamma (r8)."

    # 5. Kiểm tra Nửa chu vi và Diện tích (Bretschneider)
    if all(x in kv for x in ["a_qua", "b_qua", "c_qua", "d_qua", "p_qua"]):
        if abs(kv["p_qua"] - sum(sides)/2) > eps:
            return False, "Nửa chu vi p không khớp với tổng 4 cạnh."

    if all(x in kv for x in ["s_qua", "a_qua", "b_qua", "c_qua", "d_qua", "p_qua", "alpha_qua", "delta_qua"]):
        a, b, c, d, p = kv["a_qua"], kv["b_qua"], kv["c_qua"], kv["d_qua"], kv["p_qua"]
        # Tổng hai góc đối diện dùng trong công thức Bretschneider
        term = (p-a)*(p-b)*(p-c)*(p-d) - a*b*c*d * math.pow(math.cos(math.radians(kv["alpha_qua"] + kv["delta_qua"])/2), 2)
        if term < 0:
            return False, "Diện tích không hợp lệ (Dữ liệu tạo ra số âm dưới căn Bretschneider)."
        s_calc = math.sqrt(term)
        if abs(kv["s_qua"] - s_calc) > 0.5:
            return False, "Diện tích S không khớp với các cạnh và góc đã cho."

    return True, "Dữ liệu tứ giác hợp lệ"


if __name__=="__main__":
    
    isQuadrilateral,msg=kiem_tra_tugiac(lstVarableKnown)
    if not isQuadrilateral:
        print(msg)
    else:
      
      matrix,lstFormula,lstNameVarable=build_matrix_and_lists(data)
      newMatrix,Active=kich_hoat(matrix,lstFormula,lstNameVarable,lstVarableKnown)
      
      for r in newMatrix:
          print(" ".join(f"{x:3}" for x in r))
          
      for r in Active:
          print(f"Công thức {r["NameFormula"]} kích hoạt biến: {r["VarActive"]}={r["value"]}")
    
    pass




