import json
from AutoFormula import SmartEquation,to_rad,to_deg
import tkinter as tk

def hien_thi_ma_tran(matrix, title="Hiển thị ma trận"):
    root = tk.Tk()
    root.title(title)

    # kiểm tra ma trận rỗng
    if not matrix or not matrix[0]:
        tk.Label(root, text="Ma trận rỗng").pack(padx=10, pady=10)
        root.mainloop()
        return

    rows = len(matrix)
    cols = len(matrix[0])

    frame = tk.Frame(root, padx=10, pady=10)
    frame.pack()

    for i in range(rows):
        for j in range(cols):
            cell = tk.Label(
                frame,
                text=str(matrix[i][j]),
                width=8,
                height=2,
                borderwidth=1,
                relief="solid",
                font=("Arial", 11)
            )
            cell.grid(row=i, column=j, padx=2, pady=2)

    root.mainloop()




def print_pretty_json(data):
    """
    In dữ liệu JSON với định dạng dễ đọc (thụt đầu dòng 4 khoảng trắng).
    """
    try:
        # Chuyển đổi dict hoặc list sang chuỗi JSON định dạng đẹp
        # indent=4: thụt đầu dòng 4 khoảng trắng
        # ensure_ascii=False: giúp hiển thị tiếng Việt có dấu thay vì mã \uXXXX
        formatted_json = json.dumps(data, indent=4, ensure_ascii=False)
        print(formatted_json)
    except (TypeError, ValueError) as e:
        print(f"Lỗi: Dữ liệu không đúng định dạng JSON. Chi tiết: {e}")




# tạo ma trận,  danh sách các biến, phép tính
def build_matrix_and_lists(data):
    item = data[0]

   
    variables = item["listVar"]
    lstNameVarable = [
        {"id": i, "name": var}
        for i, var in enumerate(variables)
    ]


    results = item["result"]
    
   
    lstFormula = []
    for idx, key in enumerate(results, start=1):
        #print(key)   # r1,r2,r3,... 
        lstFormula.append({
            "id": idx,
            "name":SmartEquation(results[key]["Calcu"])
        })

    matrix = []
    for key in results:
        used_vars = set(results[key]["List"])
        row = []
        for var in variables:
            row.append(-1 if var in used_vars else 0)
        matrix.append(row)

    return matrix, lstFormula, lstNameVarable



def kich_hoat(matrix, lstFormu:list[dict], lstNameVar:list[dict], lstVarKnown:list[dict]):
    
    if not lstVarKnown:
        return matrix,[]
    
    lstFormuActivateVar=[]
    
    change=True
    while change:
        change=False
        
        if lstVarKnown:
            for i,var in enumerate(lstVarKnown):
                for j,formu in enumerate(lstFormu):
                    if matrix[j][var["id"]]==-1:
                        matrix[j][var["id"]]=1
                        formu["name"].set_value(var["name"],var["value"])
                    
        lstVarKnown.clear()
        
        for i,formu in enumerate(lstFormu):
            numPT=sum(1 for x in matrix[i] if x!=0)
            numOnes=sum(1 for x in matrix[i] if x==1)
            if numOnes==numPT-1:
                try: 
                    
                    varable,val=formu["name"].solve()
                    #print(f"công thức {formu["id"]} kích hoạt biến {varable} = {val}")
                    lstFormuActivateVar.append({"NameFormula":formu["id"],"VarActive":varable,"value":val})
                    idxj=matrix[i].index(-1)
                    lstVarKnown.append({"id":idxj,"name":lstNameVar[idxj]["name"],"value":val})
                    change=True
                    break
                except ValueError:
                    pass
    
    return matrix,lstFormuActivateVar
    





