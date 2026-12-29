from typing import List, Optional, Union


DIR = 'D:\\Games\\GOG Galaxy\\Games\\Might and Magic 1\\'
MONS = DIR + 'MONPIX.DTA'
WALLS = DIR + 'WALLPIX.DTA'
EXE = DIR + 'MM.EXE'

RLEMARKER = b'{'


class ImageSlice:
    def __init__(self, w, h, x, y, name):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.name = name
        self.ex = x+w
        self.ey = y+h


WALLSLICES = [
    ImageSlice(32, 128, 0, 0, 'left1'),
    ImageSlice(40, 96, 32, 16, 'left2'),
    ImageSlice(24, 64, 72, 32, 'left3'),
    ImageSlice(16, 32, 96, 48, 'left4'),

    ImageSlice(32, 128, 192, 0, 'right1'),
    ImageSlice(40, 96, 152, 16, 'right2'),
    ImageSlice(24, 64, 128, 32, 'right3'),
    ImageSlice(16, 32, 112, 48, 'right4'),

    ImageSlice(176, 96, 224, 0, 'mid2'),
    ImageSlice(96, 64, 400, 0, 'mid3'),
    ImageSlice(48, 32, 400, 80, 'mid4'),
    ImageSlice(16, 16, 460, 80, 'mid5'),
]

MONSTERW = 104
MONSTERH = 96
MONSTERSLICES = [ImageSlice(MONSTERW, MONSTERH, 0, 0, '')]

SCREENW = 320
SCREENH = 200
SCREENSLICES = [ImageSlice(SCREENW, SCREENH, 0, 0, '')]


v = 0x55
a = 0xaa
f = 0xff
EGA = [0, 0, 0, 0, 0, a, 0, a, 0, 0, a, a, a, 0, 0, a, 0, a, a, v, 0, a,
       a, a, v, v, v, v, v, f, v, f, v, v, f, f, f, v, v, f, v, f, f, f, v, f, f, f]

CGA0 = [0, 0, 0, 0, a, 0, a, 0, 0, f, f, f]


def egaPalette(indexes: List[int]) -> List[int]:
    """RGB palette for 4 EGA colour indexes (one per 2-bit pixel value)."""
    pal = []
    for i in indexes:
        pal += EGA[i*3:i*3+3]
    return pal


# In-game EGA colours, taken from ScummVM's MM1 engine (engines/mm/mm1).
# data/monsters.cpp PALETTE: EGA colour for pixel value n is (entry >> 4*n) & 0xf
MONSTERCOLORS = [
    0xf470, 0xf420, 0xfe20, 0xf630, 0xf420, 0xf620, 0xf460, 0xf6e0,
    0xf510, 0xfe40, 0xf420, 0xf410, 0xfd50, 0xfc90, 0xf430, 0xfc30,
    0xf770, 0xfc30, 0xf420, 0xf430, 0xf420, 0xf490, 0xf110, 0xf4e0,
    0xf430, 0xfd60, 0xf430, 0xfc20, 0xf2a0, 0xf470, 0xf4e0, 0xf250,
    0xf430, 0xf320, 0xfee0, 0xf420, 0xf220, 0xf420, 0xfdd0, 0xf420,
    0xf620, 0xfc20, 0xfc10, 0xf520, 0xf420, 0xf220, 0xf420, 0xfa50,
    0xfe20, 0xf620, 0xf470, 0xf420, 0xfe10, 0xf4e0, 0xfe40, 0xf140,
    0xf290, 0xf410, 0xf520, 0xf410, 0xfc10, 0xf120, 0xf420, 0xfe10,
    0xf520, 0xf4a0, 0xfe60, 0xfe60, 0xf620, 0xf620, 0xfce0, 0xf420,
    0xfc20, 0xfc20, 0xfd90, 0xf420,
]
MONSTERPALS = [egaPalette([(v >> (4*i)) & 0xf for i in range(4)]) for v in MONSTERCOLORS]

# maps/maps.cpp TILE_COLORS: pixel values 0..3 are EGA [0, low nibble, high nibble, 15]
WALLCOLORS = [
    0xe6, 0xe6, 0xe6, 0x72, 0x72, 0x72, 0x62, 0x62, 0x62,
    0x62, 0x62, 0xe1, 0x53, 0x53, 0xff, 0x43, 0x43, 0x63,
]
WALLPALS = [egaPalette([0, v & 0xf, (v >> 4) & 0xf, 15]) for v in WALLCOLORS]

# views/title.cpp: SCREEN0-1 and SCREEN2-9 use different colours
SCREENPALS = [egaPalette([0, 2, 4, 15])] * 2 + [egaPalette([0, 3, 5, 15])] * 8


def ztrim(b: bytes):
    return b.decode('ascii').strip()


def flags(n: int, flags: Union[str, List[str]], fail: Optional[str]) -> List[str]:
    j = 1
    r = []
    for fl in flags:
        if n & j:
            r.append(fl)
        elif fail:
            r.append(fail)
        j *= 2
    return r
