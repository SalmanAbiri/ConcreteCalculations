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
#         1.1.1. Elastic
width = 300 # mm
height = 500 # mm
effectiveDepth = 450 # mm
bottomAs = 3*30^2*0.25*3.14
fc = 30 # MPa
fy = 400 # MPa
Ec = 4700*(fc)^0.5
Es = 200000 # MPa
yBar = (width*height*height/2+(Es/Ec-1)*bottomAs*effectiveDepth)\
        /(width*height+(Es/Ec-1)*bottomAs)
inertiaTR = width*height^3/12 + width*height*(height/2-yBar)^2\
            + (Es/Ec-1)*bottomAs*(effectiveDepth-yBar)^2 # TransformedSection
fr = 0.7*fc^0.5