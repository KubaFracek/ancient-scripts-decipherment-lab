"""Pixel landscapes for the collection. All coordinates are native pixels."""
import math
from random import Random

from PIL import Image, ImageDraw, ImageFont

# Five columns, seven bits per column, top pixel first.
LETTERS = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", """
7e0909097e 7f49494936 3e41414122 7f4141221c 7f49494941 7f09090901
3e4141497a 7f0808087f 00417f4100 2040413f01 7f08142241 7f40404040
7f020c027f 7f0408107f 3e4141413e 7f09090906 3e4151215e 7f09192946
2649494932 01017f0101 3f4040403f 1f2040201f 7f2018207f 6314081463
0304780403 6151494543""".split()))
LETTERS.update({" ": "000000", ".": "60", "-": "080808", "/": "60180601"})
INK, PAPER = "#0b132b", "#fff4d7"


def title(draw, x, y, string, color, size=1, space=1):
    for char in string.upper():
        for bits in bytes.fromhex(LETTERS[char]):
            for k in range(7):
                if bits >> k & 1:
                    draw.rectangle((x, y+k*size, x+size-1, y+(k+1)*size-1), color)
            x += size
        x += space


def sky_color(a, b, t):
    return tuple(round(x+(y-x)*t) for x, y in zip(bytes.fromhex(a), bytes.fromhex(b)))


# Sky middle, horizon, mountain ridge, moon, type accent.
PALETTES = [
    ("225275", "ff9770", "804268", "#fff3c0", "#ffcb81"),
    ("41366b", "ed8383", "7f4169", "#ffe4c4", "#ffa894"),
    ("11567d", "f8c592", "497e98", "#ffeca4", "#7ff0db"),
    ("743658", "ffad57", "a95451", "#fff2ac", "#ffd16b"),
    ("263f86", "d784a8", "785396", "#fff2e4", "#a4dbff"),
    ("185275", "f69680", "6e5481", "#fff3b1", "#85ebdc"),
    ("4d3579", "fa8661", "944267", "#ffe596", "#ffbc68"),
]


def landscape(index, scripts, specimens, labs, social=False):
    idx = 5 if index is None else index
    middle, gold, ridge, moon, accent = PALETTES[idx]
    rng = Random(107+idx)
    rand = rng.randint
    width, height = (320, 160) if social else (420, 108)
    base = height-19
    city = width-78
    img = Image.new("RGB", (width, height))
    d = ImageDraw.Draw(img)
    box, ln, dot, poly = d.rectangle, d.line, d.point, d.polygon
    for y in range(height):
        k = min(y/base, 1)
        c = sky_color("091532", middle, k/.7) if k < .7 else sky_color(middle, gold, (k-.7)/.3)
        ln((0, y, width, y), c)
    for _ in range(195):
        x, y = rand(1, width-2), rand(1, base-24)
        if x < 264 and (13 if not social else 23) < y < (68 if not social else 80):
            continue
        dot((x, y), rng.choice(["#5683a5", "#ffead5", "#95bfcc"]))
        if rand(0, 15) == 0:
            ln((x-1, y, x+1, y), "#8cbfd3")
            ln((x, y-2, x, y+2), "#8cbfd3")
            dot((x, y), PAPER)
    cx, cy = city+22, base-54
    for radius, color in [(32, middle), (28, gold), (25, gold), (21, gold)]:
        for y in range(cy-radius, cy+radius+1):
            for x in range(cx-radius, cx+radius+1):
                if (x-cx)**2+(y-cy)**2 <= radius**2 and (x+y)%2 == 0:
                    dot((x,y), sky_color("213961", color, 0.06+(33-radius)*.03))
    d.ellipse((cx-19, cy-19, cx+19, cy+19), moon)
    for _ in range(14):
        x, y = cx+rand(-12, 12), cy+rand(-12, 12)
        ln((x, y, x+rand(1, 4), y), "#ffd79c")
    for _ in range(36):
        x, y = rand(0, width), rand(base-30, base-9)
        if x < 247 and y < 72:
            continue
        ln((x, y, x+rand(3, 35), y), rng.choice(["#ffb383", "#ffa881", "#ffc589"]))
    for z, color in enumerate([ridge, "343764", "1b294c"]):
        for x in range(width):
            y = base-14+z*6+int(4*math.sin(x*.069+idx+z)+2*math.cos(x*.23+z))+rand(-1, 1)
            ln((x, y, x, base), "#"+color)
    # Shore and foreground trees
    def tree(x, h):
        for y in range(h):
            w = int(min(y*.16, 3))+rand(0, 1)
            ln((x-w, base-h+y, x+w, base-h+y), INK)
        ln((x, base-h, x, base-2), INK)
    for x in range(width):
        if x < 13 or x > width-14 or (city-65 < x < city-44):
            tree(x, rand(4, 17))
    face, shade, tile = "#333256", "#141d39", "#e69065"
    def block(x, top, w, bottom=base):
        box((x, top, x+w, bottom), shade)
        box((x, top, x+w//3, bottom), face)
        ln((x, top, x, bottom), "#916079")
        ln((x, top, x+w, top), tile)
    def house(x, w, h):
        y = base-h
        block(x, y, w)
        poly([(x-2,y), (x+w//2,y-w//2), (x+w+2,y)], shade)
        ln((x-2,y, x+w//2,y-w//2), tile)
        for t in range(y+3, base-1, 5):
            for xx in range(x+2, x+w-1, 4):
                box((xx,t,xx+1,t+1), rng.choice([INK, "#ffaf5d", "#ffe099"]))
    x = 5
    while x < width:
        w = rand(4, 11)
        if idx in (3, 4):
            for i in range(w+1):
                h = round(5+3*math.sin((x+i)*.04))
                ln((x+i,base-h,x+i,base), shade)
                dot((x+i,base-h),tile if idx==3 else "#618a93")
        else:
            house(x, w, rand(3, 9))
        x += w+1
    x = city
    if idx == 6:
        # Bell tower, lantern and tiled dome
        house(x-17, 11, 42)
        for y in [base-42,base-32]:
            block(x-19, y, 15, y+2)
        ln((x-12,base-56,x-12,base-45), INK)
        box((x-11,base-55,x-6,base-53), "#f66355")
        d.ellipse((x+1,base-45,x+34,base-6), "#a9494c")
        for a in range(4):
            d.arc((x+1+a*4,base-45,x+34-a*4,base-6),180,360,"#ffab60")
        house(x+15, 5, 48)
        block(x,base-27,35)
        block(x-2,base-28,39,base-26)
        for a in range(5):
            box((x+3+a*7,base-23,x+5+a*7,base-18), "#ffd482")
        for a in [-36,-26,-5,9,23,31,43]:
            house(x+a,rand(8,15),rand(9,18))
        house(x+39,8,31)
    elif idx == 3:
        for dx, h in [(-42,29), (21,42), (-17,58)]:
            p = x+dx
            poly([(p,base-h),(p-h//2,base),(p+h//2,base)],shade)
            poly([(p,base-h),(p-h//2,base),(p-6,base)],"#bc6052")
            ln((p,base-h,p-h//2,base), accent)
        block(x+21,base-19,12)
        block(x+36,base-19,12)
        block(x+19,base-21,31,base-18)
    elif idx == 1:
        for a in [0, -36, 34]:
            for i in range(5 if not a else 3):
                w, y = 16-i*2, base-10-i*10
                block(x+a-w+6,y,2*w-12,y+10)
                box((x+a-1,y+2,x+a+1,y+5),moon)
                poly([(x+a-w-3,y-3),(x+a-w+4,y-2),(x+a,y-8),
                      (x+a+w-4,y-2),(x+a+w+3,y-3),(x+a+w,y+1),(x+a-w,y+1)], INK)
                ln((x+a-w,y,x+a+w,y),tile)
        ln((x,base-64,x,base-52), INK)
    elif idx == 4:
        for dx, h in [(-37,25),(22,38),(-8,57)]:
            p, y = x+dx, base-h
            w = h//5
            poly([(p-w-4,base),(p-w,base-h//3),(p-3,y+h//2),(p-6,y+4),
                  (p+w,y),(p+w+1,y+h//3),(p+w+6,y+h//2),
                  (p+w+1,y+h//2),(p+w,y+2*h//3),(p+5,y+2*h//3),
                  (p+6,base-11),(p+w+5,base)], shade)
            ln((p+w,y,p+w+1,y+h//3,p+w+6,y+h//2,p+w+1,y+h//2),tile)
            ln((p+2,y+h//3,p+w,y+h//3), "#99627b")
    elif idx == 0:
        for a in [-30,-6,19]:
            h = rand(25,41)
            block(x+a,base-h,19)
            for k in range(4):
                block(x+a+k*5,base-h-3,3,base-h)
                box((x+a+k*5+2,base-h+6,x+a+k*5+2,base-h+10),moon)
        block(x-35,base-16,74)
        for k in range(8):
            box((x-31+k*9,base-11,x-28+k*9,base),INK)
    else:
        for a in [-46,-40,35,41]:
            tree(x+a,rand(23,36))
        for a in range(6):
            p = x-28+a*10
            block(p,base-34,6)
            block(p-1,base-37,8,base-34)
            block(p-1,base-6,8,base-3)
            ln((p+2,base-33,p+2,base-7), "#b3676a" if idx==2 else "#736484")
        block(x-33,base-40,66,base-38)
        if idx == 5:
            poly([(x-35,base-41),(x,base-55),(x+35,base-41)],shade)
            ln((x-35,base-41,x,base-55,x+35,base-41), "#ffba73",2)
            ln((x-23,base-43,x,base-51,x+23,base-43), face)
        else:
            for a in [-28,13]:
                poly([(x+a,base-41),(x+a-2,base-52),(x+a+5,base-45),
                      (x+a+10,base-45),(x+a+17,base-52),(x+a+15,base-41)], shade)
        for a in range(3):
            block(x-32-3*a,base-4+2*a,64+6*a,base-2+2*a)
    for y in range(base+1, height):
        ln((0,y,width,y), "#142340")
        for _ in range(95):
            k = rand(0,width-1)
            color = img.getpixel((k,base-2*(y-base)))
            if abs(k-cx)<rand(6,23) and rand(0,2)==0:
                color = rng.choice([tile, moon])
            ln((k,y,k+rand(1,6),y),color)
    for k in range(6):
        x,y = city-55+rand(-7,23),base-42-rand(-8,9)
        ln((x-2,y-1,x,y,x+2,y-1), INK)
    # Foreground title and specimen strip
    y = 27 if not social else 23
    label = ("Ancient Scripts" if idx == 5 else
             "Historical" if idx == 6 else scripts[idx][1])
    def heading(x, y, text, size, spacing):
        title(d,x+1,y+2,text, INK,size,spacing)
        title(d,x,y,text, PAPER,size,spacing)
    if idx == 6:
        heading(19,y-9,label,3,3)
        heading(19,y+18,"Ciphers",3,3)
        x, y = (206,52) if social else (244,43)
        for t in range(90):
            a = (x-94+t, y+17+round(5*math.sin(t/12)))
            if t%6 < 3:
                dot(a, "#ffcb81")
        # A folded letter and a wax seal
        letter = Image.new("RGBA",(45,32))
        l = ImageDraw.Draw(letter)
        l.rectangle((0,0,44,31),INK)
        l.rectangle((2,2,42,29),"#e89955")
        l.rectangle((3,3,41,28), "#ffe4a3")
        l.line((2,28,21,11,42,28), "#d98a4f",2)
        l.polygon([(2,3),(22,20),(42,3)], PAPER)
        l.line((2,3,22,20,42,3), "#b0644a",2)
        l.ellipse((16,12,28,24), "#8f263b")
        l.ellipse((17,12,27,22), "#ee4946")
        l.ellipse((19,14,25,20), "#b82636")
        l.line((19,15,22,14),"#ffbc74")
        letter = letter.rotate(12, expand=True)
        img.paste(letter, (x-25,y-21), letter)
    else:
        size = 2 if idx==1 or social else 3
        heading(18,y-6,label,size,2)
        items = ([(s,s[4]) for s in scripts] if idx==5 else
                 [(scripts[idx],n) for n in specimens[idx]])
        for i,(s,n) in enumerate(items):
            path = labs / s[0] / "assets" / s[3]
            face = ImageFont.truetype(str(path),100)
            mask = Image.new("L",(220,220))
            ImageDraw.Draw(mask).text((110,110),chr(n),font=face,anchor="mm",fill=255)
            mask = mask.crop(mask.getbbox())
            mask.thumbnail((22,20), Image.Resampling.LANCZOS)
            mask = mask.point(lambda v: 255 if v>80 else 0)
            x = 30 + (41 if idx==5 else 34)*i - mask.width//2
            top = y+30-mask.height//2
            img.paste(INK,(x+1,top+1,x+1+mask.width,top+1+mask.height),mask)
            img.paste(s[5],(x,top,x+mask.width,top+mask.height),mask)
    return img.resize((width*4,height*4),Image.Resampling.NEAREST)
