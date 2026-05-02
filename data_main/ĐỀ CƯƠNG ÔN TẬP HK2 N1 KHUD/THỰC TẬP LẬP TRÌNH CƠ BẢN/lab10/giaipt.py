import math
def giaiptb1(a,b):
   if a==0:
       if b==0:
           return "Phương trình có vô số nghiệm"
       return "Phương trình vô nghiệm"
   return f"Phương trình có 1 nghiệm duy nhất: {-b/a}"
def giaiptb2(a,b,c):
    if(a==0):
        if b==0:
            return f"Phương trình vô nghiệm !"
        else:
            return f"Phương trình có một nghiệm: x = {-c/b}"
    delta = b*b-4*a*c
    if delta > 0:
        x1= float((-b+math.sqrt(delta))/(2*a))
        x2=float((-b-math.sqrt(delta))/(2*a))
        return f"Phương trình có 2 nghiệm là: x1 = {x1} và x2 = {x2}"
    elif delta==0:
        x=-b/(2*a)
        return f"Phương trình có nghiệm là : x1 = x2 = {x}"
    else:
        return f"Phương trình vô nghiệm !"    