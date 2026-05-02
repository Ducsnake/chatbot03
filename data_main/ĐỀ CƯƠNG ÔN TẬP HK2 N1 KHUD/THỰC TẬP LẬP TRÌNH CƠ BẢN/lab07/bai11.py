c={1,3,4,5,26,7,8,10,18}
jav={1,7,15,18,25,5,6}
py={1,5,6,22,14,15,12,32,36,8,9,10,11,12,24,16,17,18,19,20}
a=c.intersection(jav,py)
b=c.intersection(jav)^a
d=c.intersection(py)^a
e=jav.intersection(py)^a
g=py-(b|d|a|e)
h=jav-(b|d|a|e)
j=c-(b|d|a|e)
print(f"có {len(a)} sinh viên thi 1 ngôn ngữ")
print(f"có  {len(d)+len(b)+len(e)} sinh viên thi 2 ngôn ngữ")
print(f"có  {len(g)+len(h)+len(j)} sinh viên thi 1 ngôn ngữ ")