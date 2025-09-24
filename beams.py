# ino A

"""
1. Flexural
    1.1. beams with rebar at bottom
        1.1.1. Elastic
        1.1.2. Elastoplastic
        1.1.3. Plastic
"""

# 1. Flexural
#     1.1. beams with rebar at bottom
#         1.1.1. Elastic (example 4.1)
width = 300 # mm
height = 500 # mm
effectiveDepth = 450 # mm
bottomAs = 3 * (30 ** 2) * 0.25 * 3.14
fc = 30 # MPa
fy = 400 # MPa
Ec = 4700 * (fc ** 0.5)
Es = 200000 # MPa
yBar = (width*height*height/2+(Es/Ec-1)*bottomAs*effectiveDepth)\
        /(width*height+(Es/Ec-1)*bottomAs)
inertiaTR = width*height**3/12 + width*height*(height/2-yBar)**2\
            + (Es/Ec-1)*bottomAs*(effectiveDepth-yBar)**2 # TransformedSection
fr = 0.7*fc**0.5
Mr = fr*inertiaTR/(height-yBar)*10**(-6) # KN.m
Mu = Mr*10**6
ft_max = Mu*(height-yBar)/(inertiaTR) # MPa 
fc_max = Mu*yBar/inertiaTR # MPa
fs = (Es/Ec)*Mu*(effectiveDepth-yBar)/inertiaTR # MPa

# 1. Flexural
#     1.1. beams with rebar at bottom
#         1.1.1. Elastic (example 4.1)
#         1.1.2. Elasto-Plastic
width = 300 # mm
height = 500 # mm
effectiveDepth = 450 # mm
bottomAs = 3 * (30 ** 2) * 0.25 * 3.14
fc = 30 # MPa
fy = 400 # MPa
Ec = 4700 * (fc ** 0.5)
Es = 200000 # MPa
p = bottomAs/(width*effectiveDepth)
tempFloat = -(Es/Ec)*p+((Es/Ec)**2*p**2+2*(Es/Ec)*p)**0.5
yBar = tempFloat*effectiveDepth
inertiaTR = (1/3)*width*yBar**3 + (Es/Ec)*bottomAs*(effectiveDepth-yBar)**2 # TransformedSection
fc_max = 0.5*fc # MPa
ft_max = 0 # MPa
Mu = fc_max*inertiaTR/yBar*10**(-6) # KN.m
fs = (Es/Ec)*Mu*10**6*(effectiveDepth-yBar)/inertiaTR # MPa
print (12)