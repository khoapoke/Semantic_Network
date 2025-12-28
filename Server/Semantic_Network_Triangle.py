import math
from Semantic_Network import *

# alpha_tri + beta_tri + delta_tri - pi=0
# a_tri/sin(alpha_tri)=b_tri/sin(beta_tri)
# b_tri/sin(beta_tri)=c_tri/sin(delta_tri)
# p_tri=(a_tri+b_tri+c_tri)/2
# s_tri=sqrt(p_tri*(p_tri-a_tri)*(p_tri-b_tri)*(p_tri-c_tri))
# s_tri=(ha_tri*a_tri)/2
# s_tri=(hb_tri*b_tri)/2
# s_tri=(hc_tri*c_tri)/2




data=[
  {
    "listVar": [   # danh sách biến( yếu tố trong công thức )
      "alpha_tri",
      "beta_tri",
      "delta_tri",
      "a_tri",
      "b_tri",
      "c_tri",
      "p_tri",
      "s_tri",
      "ha_tri",
      "hb_tri",
      "hc_tri"
    ],
    "result": {     # cấu trúc result này đã được xử lý thể giống ở dưới được gửi từ client( danh sách công thúc)
      "r1": {
        "Calcu": "alpha_tri + beta_tri + delta_tri - pi=0",
        "List": ["alpha_tri", "beta_tri", "delta_tri"]
      },
      "r2": {
        "Calcu": "a_tri/sin(alpha_tri)=b_tri/sin(beta_tri)",
        "List": ["a_tri", "alpha_tri", "b_tri", "beta_tri"]
      },
      "r3": {
        "Calcu": "b_tri/sin(beta_tri)=c_tri/sin(delta_tri)",
        "List": ["b_tri", "beta_tri", "c_tri", "delta_tri"]
      },
      "r4": {
        "Calcu": "p_tri=(a_tri+b_tri+c_tri)/2",
        "List": ["p_tri", "a_tri", "b_tri", "c_tri"]
      },
      "r5": {
        "Calcu": "s_tri=sqrt(p_tri*(p_tri-a_tri)*(p_tri-b_tri)*(p_tri-c_tri))",
        "List": ["s_tri", "p_tri", "a_tri", "b_tri", "c_tri"]
      },
      "r6": {
        "Calcu": "s_tri=(ha_tri*a_tri)/2",
        "List": ["s_tri", "ha_tri", "a_tri"]
      },
      "r7": {
        "Calcu": "s_tri=(hb_tri*b_tri)/2",
        "List": ["s_tri", "hb_tri", "b_tri"]
      },
      "r8": {
        "Calcu": "s_tri=(hc_tri*c_tri)/2",
        "List": ["s_tri", "hc_tri", "c_tri"]
      }
    }
  }
]




lstVarableKnown=[
    {"id":0,"name":"alpha_tri","value":100},
    #{"id":1,"name":"beta_tri","value":50},
    #{"id":2,"name":"delta_tri","value":90},
    #{"id":3,"name":"a_tri","value":20},
    #{"id":4,"name":"b_tri","value":200}, #c=45.48
    #{"id":5,"name":"c_tri","value":200}
    
]




def kiem_tra_tamgiac(lstVarableKnown):
    kv = {v["name"]: v["value"] for v in lstVarableKnown}
    eps = 1e-4 # Nên để 1e-4 vì số thực tính toán lượng giác hay bị lệch nhẹ

    # 1. Kiểm tra giá trị dương
    for k, v in kv.items():
        if v <= 0: return False, f"{k} phải lớn hơn 0."

    # 2. Kiểm tra Góc
    angles = [kv.get(x) for x in ["alpha_tri", "beta_tri", "delta_tri"] if x in kv]
    if len(angles) == 2 and sum(angles) >= 180:
        return False, "Tổng 2 góc đã biết lớn hơn hoặc bằng 180°."
    if len(angles) == 3 and abs(sum(angles) - 180) > eps:
        return False, "Tổng 3 góc không bằng 180°."

    # 3. Bất đẳng thức cạnh
    sides = [kv.get(x) for x in ["a_tri", "b_tri", "c_tri"] if x in kv]
    if len(sides) == 3:
        a, b, c = sides
        if a + b <= c + eps or a + c <= b + eps or b + c <= a + eps:
            return False, "Vi phạm bất đẳng thức tam giác (tổng 2 cạnh phải > cạnh còn lại)."

    # 4. Định luật Sin (Chỉ kiểm tra những cặp biến đang có)
    # a/sinA = b/sinB = c/sinC
    check_sin = []
    if "a_tri" in kv and "alpha_tri" in kv:
        check_sin.append(kv["a_tri"] / math.sin(math.radians(kv["alpha_tri"])))
    if "b_tri" in kv and "beta_tri" in kv:
        check_sin.append(kv["b_tri"] / math.sin(math.radians(kv["beta_tri"])))
    if "c_tri" in kv and "delta_tri" in kv:
        check_sin.append(kv["c_tri"] / math.sin(math.radians(kv["delta_tri"])))
    
    if len(check_sin) > 1:
        for i in range(len(check_sin) - 1):
            if abs(check_sin[i] - check_sin[i+1]) > 0.1: # Độ lệch cho phép nới lỏng tí
                return False, "Mâu thuẫn giữa Cạnh và Góc (Định luật Sin)."

    # 5. Kiểm tra Diện tích (S) và Các đường cao (ha, hb, hc)
    
        
    if "s_tri" in kv and "a_tri" in kv and "ha_tri" in kv:
        if abs(kv["s_tri"] - 0.5 * kv["a_tri"] * kv["ha_tri"]) > eps:
            return False, "Diện tích không khớp với cạnh a và đường cao ha."
        
    if "s_tri" in kv and "b_tri" in kv and "hb_tri" in kv:
        if abs(kv["s_tri"] - 0.5 * kv["b_tri"] * kv["hb_tri"]) > eps:
            return False, "Diện tích không khớp với cạnh b và đường cao hb."
        
    if "s_tri" in kv and "c_tri" in kv and "hc_tri" in kv:
        if abs(kv["s_tri"] - 0.5 * kv["c_tri"] * kv["hc_tri"]) > eps:
            return False, "Diện tích không khớp với cạnh c và đường cao hc."
        
    # Kiểm tra tính hợp lệ của đường cao so với cạnh kề
    if "ha_tri" in kv:
        if "b_tri" in kv and kv["ha_tri"] > kv["b_tri"] + eps:
            return False, "đường cao ha không thể lớn hơn cạnh b."
        if "c_tri" in kv and kv["ha_tri"] > kv["c_tri"] + eps:
            return False, "đường cao ha không thể lớn hơn cạnh c."
            
    if "hb_tri" in kv:
        if "a_tri" in kv and kv["hb_tri"] > kv["a_tri"] + eps:
            return False, "đường cao hb không thể lớn hơn cạnh a."
        if "c_tri" in kv and kv["hb_tri"] > kv["c_tri"] + eps:
            return False, "đường cao hb không thể lớn hơn cạnh c."

    if "hc_tri" in kv:
        if "a_tri" in kv and kv["hc_tri"] > kv["a_tri"] + eps:
            return False, "đường cao hc không thể lớn hơn cạnh a."
        if "b_tri" in kv and kv["hc_tri"] > kv["b_tri"] + eps:
            return False, "đường cao hc không thể lớn hơn cạnh b."
        
        
    # 6. Kiểm tra Nửa chu vi (p)
    if all(x in kv for x in ["a_tri", "b_tri", "c_tri", "p_tri"]):
        if abs(kv["p_tri"] - (kv["a_tri"] + kv["b_tri"] + kv["c_tri"])/2) > eps:
            return False, "Nửa chu vi p không khớp với 3 cạnh."

    # 7. Kiểm tra Heron (S và 3 cạnh)
    if all(x in kv for x in ["s_tri", "a_tri", "b_tri", "c_tri", "p_tri"]):
        a, b, c, p, s = kv["a_tri"], kv["b_tri"], kv["c_tri"], kv["p_tri"], kv["s_tri"]
        s_heron = math.sqrt(p * (p - a) * (p - b) * (p - c))
        if abs(s - s_heron) > 0.1:
            return False, "Diện tích S không khớp với công thức Heron."

    return True, "dữ liệu hợp lệ"  # "OK"



if __name__=="__main__":
    
    
    
    
    
    isTriagle,msg=kiem_tra_tamgiac(lstVarableKnown)
    if not isTriagle:
        print(msg)
    else:
        matrix,lstFormula,lstNameVarable=build_matrix_and_lists(data)
        newMat,Active=kich_hoat(matrix,lstFormula,lstNameVarable,lstVarableKnown)
        
        
        for r in newMat:
            print(" ".join(f"{x:3}" for x in r))
        
        for r in Active:
            print(f"Công thức {r["NameFormula"]} kích hoạt biến: {r["VarActive"]}={r["value"]}")
    
   
    pass
    
    

