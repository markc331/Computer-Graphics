from PIL import Image
img = Image.new('RGB', (360, 240))
pixels = img.load()

#intializing variables
R = 100
d = 5/4 - R
x = 0
y = R
#drawing portions of the circle
while x <= y:
    pixels[180 + x, 120 - y] = (250,0,0) #0-45
    pixels[180 + y, 120 - x] = (250,0,0) #45-90
    pixels[180 + y, 120 + x] = (250,0,0) #90-135
    pixels[180 + x, 120 + y] = (250,0,0) #135-180
    pixels[180 - x, 120 + y] = (250,0,0) #180-225
    pixels[180 - y, 120 + x] = (250,0,0) #225-270
    pixels[180 - y, 120 - x] = (250,0,0) #270-315
    pixels[180 - x, 120 - y] = (250,0,0) #315-360

    x = x + 1
    if d < 0:
        d += 2 * x + 3
    else:
        d += 2 * (x - y) + 5
        y = y - 1
img.show()
img.save("circle.png")


#Circle Fill
for x in range(360):
    for y in range(240):
        #scanline
        if ((x - 180) ** 2 + (y - 120) ** 2 < R ** 2 ): 
            pixels[x, y] = (255,0,0) 
img.show()
img.save("circle_fill.png")

#anti-aliasing
def antialias(x, y):
    z = 0.2
    factor = (1 - z) / 4
    pixel = pixels[x, y]

    r = pixel[0] * z
    g = pixel[1] * z
    b = pixel[2] * z
    
    #top-left
    if(x !=0 and y!=0):
        r += pixels[x - 1, y - 1][0] * factor
        g += pixels[x - 1, y - 1][1] * factor
        b += pixels[x - 1, y - 1][2] * factor

    #top-mid
    if(y != 0):
        r += pixels[x, y - 1][0] * factor
        g += pixels[x, y - 1][1] * factor
        b += pixels[x, y - 1][2] * factor
    
    #top-right
    if(y != 0 and x != 360-1):
        r += pixels[x + 1, y - 1][0] * factor
        g += pixels[x + 1, y - 1][1] * factor
        b += pixels[x + 1, y - 1][2] * factor
   
    #bottom-left
    if(y != 240-1 and x != 0):
        r += pixels[x - 1, y + 1][0] * factor
        g += pixels[x - 1, y + 1][1] * factor
        b += pixels[x - 1, y + 1][2] * factor

    #bottom-mid
    if(y != 240-1):
        r += pixels[x, y + 1][0] * factor
        g += pixels[x, y + 1][1] * factor
        b += pixels[x, y + 1][2] * factor

    #bottom-right
    if(y != 240-1 and x != 360 -1):
        r += pixels[x + 1, y + 1][0] * factor
        g += pixels[x + 1, y + 1][1] * factor
        b += pixels[x + 1, y + 1][2] * factor

    #left
    if x != 0:
        r += pixels[x - 1, y][0] * factor
        g += pixels[x - 1, y][1] * factor
        b += pixels[x - 1, y][2] * factor
        
    #right
    if(x != 360-1):
        r += pixels[x + 1, y][0] * factor
        g += pixels[x + 1, y][1] * factor
        b += pixels[x + 1, y][2] * factor

    return (int(r), int(g), int(b))

img2 = Image.new('RGB', (360, 240))
pixels_aa = img2.load()

for x in range(360):
    for y in range(240):
        pixels_aa[x, y] = antialias(x, y)
img2.show()
img2.save("circle_antialais.png")
