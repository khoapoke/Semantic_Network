from sympy import symbols, Eq, solve, sympify, pi


# đổi sang raddian
def to_rad(deg):
    return abs(deg)*pi/180
# đổi sang độ
def to_deg(rad):
    return abs(rad)*180/pi

class SmartEquation:
    def __init__(self, expression):
        # Loại bỏ khoảng trắng và chuẩn hóa
        self.expressStr = expression.replace(" ", "")
        if "=" not in self.expressStr:
            raise ValueError("Phương trình phải có dấu '='")
            
        left, right = self.expressStr.split("=")
        
        # sympify sẽ tự hiểu 'pi', 'sin', 'cos', 'sqrt' nếu viết đúng tên
        self.left_expr = sympify(left)
        self.right_expr = sympify(right)
        # print(self.left_expr)    #sin(pi*a/180) + cos(pi*b/180)
        # print(self.right_expr)   #1


        # Lấy danh sách biến, loại bỏ 'pi' vì pi là hằng số, không phải biến
        self.variables = sorted(
            [v for v in (self.left_expr.free_symbols | self.right_expr.free_symbols) 
             if v.name != 'pi'], 
            key=lambda v: v.name
        )
        self.values = {}

    def set_value(self, var_name, value):
        # Danh sách các từ khóa để nhận diện biến góc
        angle_keywords = ['alpha', 'beta', 'delta', 'gamma', 'theta', 'phi']
        
        # Kiểm tra xem tên biến có chứa từ khóa góc nào không
        is_angle = any(key in var_name.lower() for key in angle_keywords)
        
        if is_angle:
            self.values[var_name] = to_rad(value)
        else:
            self.values[var_name] = value # Để nguyên dạng số (int/float)

    def solve(self):
        unknowns = [v for v in self.variables if v.name not in self.values]

        if len(unknowns) == 1:
            target_var = unknowns[0]
            #print(type(target_var.name))
            # Thế các giá trị đã biết vào phương trình
            eq = Eq(self.left_expr.subs(self.values), self.right_expr.subs(self.values))
         
            # Giải phương trình
            result = solve(eq, target_var) 
            #print(result) #[pi/3, 5*pi/3]
            
            if result:
                # result thường là một list [sol1, sol2, ...]
                # Lấy nghiệm đầu tiên và chuyển sang giá trị số
                #sol = result[1] if len(result)==2 and result[1]>result[0] else result[0] # lấy nghiệm dương
                sol=result[0]
                # Danh sách các từ khóa để nhận diện biến góc
                angle_keywords = ['alpha', 'beta', 'delta', 'gamma', 'theta', 'phi']
                
                # Kiểm tra xem tên biến có chứa từ khóa góc nào không
                is_angle = any(key in target_var.name.lower() for key in angle_keywords)
                
                try:
                    if is_angle:
                        
                        deg_val=to_deg(sol) # đổi ra độ trước
                        #print(deg_val)
                        result_val = float(deg_val.evalf()) # ròi ép về kiểu số thập phân, cho th độ là số lẻ
                        
                    else:
                        # evalf() giúp tính toán các biểu thức chứa pi ra số thực
                        result_val = float(sol.evalf())
                    
                    self.values[target_var.name] = result_val
                    return target_var.name, result_val
                except:
                    return None, f"Không thể chuyển đổi nghiệm {sol} sang số thực"
            else:
                return None, "Không tìm được nghiệm"
        
        # ... (các phần len == 0 hoặc > 1 giữ nguyên như cũ)
        return None, f"Còn {len(unknowns)} biến chưa biết"
    def __str__(self):
        return f"Phương trình: {self.expressStr} | Giá trị hiện tại: {self.values}"



if __name__=="__main__":
   
    
    # r0=SmartEquation("s_tri=a_tri*b_tri")
    # r0.set_value("a_tri",2812.972)
    # r0.set_value("b_tri",84.1231227)
    # var,val=r0.solve()
    # print(f"{var}={val}")
    r1 =SmartEquation("a/sin(alpha_tri)=b/sin(beta_tri)")
    
    r1.set_value("a",100)
    #r1.set_value("b",200)
    
    #r1.set_value("alpha_tri",30)
    r1.set_value("beta_tri",55)
    
        
    var,val=r1.solve()
    print(f"{var}={val}")
    pass



