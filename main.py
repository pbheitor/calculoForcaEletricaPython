

import math

#const k
k = 8.988e9

# pos q1
x1 = 1
y1 = 1
z1 = 1

# pos q2
x2 = 2
y2 = 2
z2 = 2

#valor das cargas
q1 = 9e-9
q2 = -4e-9

# vetor r e seu módulo
rx = x2 - x1 # pos em x
ry = y2 - y1 # pos em y
rz = z2 - z1 # pos em z

vetor_r = [rx,ry,rz]
moduloR = math.sqrt((rx**2) + (ry**2) + (rz**2))

# versor
versor = []
for i in vetor_r:
  versor_un = i / moduloR
  versor.append(versor_un)


## lei de coulomb (módulo da força elétrica)
forca_e = k * (abs(q1) * abs(q2) / moduloR**2)


#Print do resultado:
print(f"F-1,2 = {forca_e} * {versor} N")



