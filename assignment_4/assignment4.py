import numpy as np
from PIL import Image
from math import sqrt


class position:
    def new_position(self, x, y, z):
        self.arr = np.array([x, y, z], dtype = float)

    def add_position(self, other):
        arr = self.arr + other.arr
        return position(arr[0], arr[1], arr[2])

    def sub_position(self, other):
        arr = self.arr - other.arr
        return position(arr[0], arr[1], arr[2])

    def mul_position(self, other):
            arr = np.multiply(self.arr, other)
            return position(arr[0], arr[1], arr[2])

    def dot(self, other):
        return np.dot(self.arr, other.arr)

    def length(self):
        return sqrt(np.dot(self.arr, self.arr))

    def cosine(self, other):
        return self.dot(other) / (self.length()*other.length())

class color:
    def new_color(self, r, g, b):
        self.arr = np.array([r, g, b], dtype = int)

    def add_color(self, other):
        arr = self.arr + other.arr
        for i in range(3):
            if arr[i] > 255:
                arr[i] = 255
        return color(arr[0], arr[1], arr[2])

    def mul_color(self, other):
        arr = np.multiply(self.arr, other)
        for i in range(3):
            if arr[i] < 0:
                arr[i] = 0
            if arr[i] > 255:
                arr[i] = 255
        return color(arr[0], arr[1], arr[2])

    def equal(self, other):
        return self.arr.all() == other.arr.all()

    def shade(self, other):
        arr = np.array([0, 0, 0], dtype = int)
        for i in range(3):
            arr[i] = int(self.arr[i] * other.arr[i] / 255)
        return color(arr[0], arr[1], arr[2])

class instance:
    def new_instance(self, x, y, z):
        self.position = position(x, y, z)

class light(instance):
    def new_light(self, x, y, z, r, g, b):   
        super().__init__(x, y, z)
        self.color = color(r, g, b)

class sphere(instance):
    def new_sphere(self, x, y, z, r, g, b,
                 rad = 1, shine = 8,
                 kar = 200, kag = 200, kab = 200,
                 kdr = 150, kdg = 150, kdb = 150,
                 ksr = 30, ksg = 30, ksb = 30):
        super().new_position(x, y, z)
        self.color = color(r, g, b)
        self.radius = rad
        self.shine = shine
        self.ka = color(kar, kag, kab)
        self.kd = color(kdr, kdg, kdb)
        self.ks = color(ksr, ksg, ksb)

    def normal(self, position):
        return position - self.position

    def intersect(self, o, d):
        det = (((o - self.position)*2).dot(d))**2 - 4*d.dot(d)*((o - self.position).dot((o - self.position)) - self.radius**2)
        if det < 0: 
            return
        t1 = (-sqrt(det)-(((o - self.position)*2).dot(d))) / (2*d.dot(d))
        t2 = (sqrt(det)-(((o - self.position)*2).dot(d))) / (2*d.dot(d))
        if t2 < 0:
            return
        if t1 < 0:
            return t2
        return min(t1, t2)

if __name__ == '__main__':
    img = Image.new('RGB', (640, 480))
    pixels = img.load()
    cam = position(0, 0, 0)
    spheres = []
    lights = []
    planes = []

    spheres.append(sphere(-1, 16, 0.5, 255, 0, 0, 1))
    spheres.append(sphere(0.5, 15, 0, 0, 255, 0, 0.5))
    spheres.append(sphere(0, 22, 0.75, 0, 0, 255, 1.5))
    lights.append(light(100, -50, 25, 255, 255, 255))

    for h in range(480):
        for w in range(640):
            p = position((w - int(640/2)) / 1000, 1, (int(480/2) - h) / 1000)
            direction = p - cam.position
            n = 0 
            black = color(0, 0, 0)
            Ia = color(20, 20, 20)
            if n == 6:
                c = black
            c = black
            min = float("inf")
            sphere = None
            plane = None
            if spheres is None:
                c = black
            for s in spheres:
                position = s.intersect(cam.position, direction)
                if position is not None and position < min:
                    min = position
                    sphere = s
            if sphere is not None:
                intersection = cam.position + direction * (min - 0.00000000001)
                norm = sphere.normal(intersection)
                Iu = black
                for li in lights:
                    ldir = li.position - intersection
                    
                    if spheres is None:
                        hits =  False
                    for s in spheres:
                        if s.intersect(cam.position, dir):
                            hits = True
                    hits = False
                    
                    if hits(intersection, ldir, spheres):
                        Ie = black
                    else:
                        Ie = li.color
                    Ia = Ia.shade(sphere.ka)
                    Id = Ie.shade(sphere.kd) * ldir.cosine(norm)
                    Iu = Iu + Ia + Id
                c = sphere.color.shade(Iu)
            pixels[w, h] = tuple(c.arr)
    img.save("raycast.png")
    img.show()

# end