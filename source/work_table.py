"""Where every piece of the table goes. Imported by build.py. Sizes are in metres."""
import math, random
from mathutils import Matrix, Vector
NAME = 'Work table'
from live import Live, control, frame, least, number


from live import Live, control, frame, least, number


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
LONG = control('Length', 'L', 1.22, .70, 3.0); WIDE = control('Width', 'W', .76, .45, 1.4); HIGH = control('Height', 'H', .735, .40, 1.0); OPEN = control('Drawer open', 'A', 0., 0., .6, tip='Pulls the drawer out. It stops before it falls')
BOARDS, TOP = 4, .023    # how many boards the top has, and how thick it is
LEG, THIN = .048, .020   # the legs, and how much is cut off their inside faces at the foot
APRON, RAIL = .128, .020 # the boards under the top: their height and thickness
ENDS, SIDES = .055, .045 # how far the top hangs over
DRAWER = .46             # how wide the drawer is
FACE = WIDE / 2 - SIDES  # from the middle to the outside of the legs, front and back
SPAN = LONG / 2 - ENDS   # and from the middle to the outside of the legs at the ends
UNDER = HIGH - TOP; UPPER, LOWER, GAP = .018, .024, .002; TALL = APRON - UPPER - LOWER - 2 * GAP   # the rails above and below the drawer, and the height of its front
FRONT = -(FACE - .004); DEEP = WIDE - 2 * SIDES - .060; DZ = UNDER - UPPER - GAP - TALL / 2
MOVING = [('drawer', frame(X, Y, (0, FRONT, DZ)), [('LOCATION', 'y', -.45, 0.)], 'location', 1, FRONT - least(OPEN, DEEP - .10))]
WOOD = 'Indoor pine'; MATERIALS = {'wood-pine-aged/Aged pine': [WOOD, WOOD + ' end grain'], 'wood-oak/Oak wood': ['Oak', 'Oak end grain'], 'forged-iron/Forged iron': ['Forged iron']}
GROUPS = {'wooden-board/Wooden board': ['Wooden board'], 'metal-fastener/Metal fastener': ['Metal fastener'], 'wooden-peg/Wooden peg': ['Wooden peg'], 'turned-part/Turned part': ['Turned part']}
OUTLINES = {'turned-part/Turned part': ['Drawer knob']}


def board(name, length, width, thick, x, y, at, seed, on=None, detail=None, **k):   # length runs along x, and width along y
    return dict(name=name, group='Wooden board', set=dict(dict(Length=length, Width=width, Thickness=thick, Seed=seed, Edge_radius=.0022, Edge_wear=.5, Tool_marks=.5, Knocks=.35, Warp=.05, Cracks=.25), **k), mat={'Wood': WOOD, 'End grain': WOOD + ' end grain'}, at=frame(x, y, at), on=on, detail=detail)
def nail(name, x, y, at, seed, on=None, length=.045, size=.0095): return dict(name=name, group='Metal fastener', set=dict(Length=length, Size_1=size, Height_1=.0022, Shaft_width=.0035, Seed=seed), mat={'Metal': 'Forged iron'}, at=frame(x, y, at), on=on)
def peg(name, x, y, at, seed): return dict(name=name, group='Wooden peg', set=dict(Length=.032, Thickness=.0085, Above_ground=.0009, Point=0., Notch=0., Knife_marks=.5, Bend=0., Hammered=.25, Seed=seed), mat={'Wood': 'Oak', 'End grain': 'Oak end grain'}, at=frame(x, y, at))


def pieces():
    out = []; each = WIDE / BOARDS; n = 0; mid = UNDER - APRON / 2; between = (SPAN - LEG) * 2; inner = (FACE - LEG) * 2
    for i in range(BOARDS):
        y = each * (i - (BOARDS - 1) / 2.); out.append(board(f'top board {i + 1}', LONG, each - .0008, TOP, (1 - i % 2 * 2, 0, 0), (0, 1 - i % 2 * 2, 0), (0, y, HIGH - TOP / 2), 41 + i, Edge_wear=.7, Knocks=.6, Tool_marks=.6, Point_spacing=1.6, Edge_radius=.0025 if i in (0, BOARDS - 1) else .0016, Warp=0.))
        for s in (-1, 1):   # nailed down through the ends
            for q in (-1, 1): n += 1; out.append(nail(f'top nail {n}', (math.cos(n), math.sin(n), 0), (-math.sin(n), math.cos(n), 0), ((SPAN - .004 - RAIL / 2) * s, y + each * (q * .27), HIGH - .0004), n % 5 + 1))
    p = 0
    for sx in (-1, 1):
        for sy in (-1, 1):   # the straight faces are outside, and the tapered ones inside
            name = f'{"front" if sy < 0 else "back"} {"left" if sx < 0 else "right"}'; out.append(board(f'{name} leg', UNDER, LEG, LEG, (0, 0, -1), (0, sy, 0) if sx == sy else (sx, 0, 0), ((SPAN - LEG / 2) * sx, (FACE - LEG / 2) * sy, UNDER / 2), 11 + (sx + 1) + (sy + 1) // 2, Taper=THIN, Taper_start=APRON + .012, Edge_wear=.75, Knocks=.6, Edge_radius=.0028))
            for z in (UNDER - .034, UNDER - APRON + .034):
                p += 1; out.append(peg(f'peg {p}', Y, Z, (SPAN * sx, (FACE - .021) * sy, z), p % 5 + 1) if sx > 0 else peg(f'peg {p}', Z, Y, (SPAN * sx, (FACE - .021) * sy, z), p % 5 + 1))
                p += 1; out.append(peg(f'peg {p}', Z if sy > 0 else X, X if sy > 0 else Z, ((SPAN - .021) * sx, FACE * sy, z), p % 5 + 1))
    for s, n in ((-1, 'left'), (1, 'right')): out.append(board(f'{n} end', inner + .002, APRON, RAIL, Y, (0, 0, s), ((SPAN - .004 - RAIL / 2) * s, 0, mid), 21 + s, detail=None))
    out.append(board('back rail', between + .002, APRON, RAIL, (-1, 0, 0), Z, (0, FACE - .004 - RAIL / 2, mid), 24))
    y = FRONT + RAIL / 2; stub = (between - DRAWER) / 2 - .001
    for s, n in ((-1, 'left'), (1, 'right')): out.append(board(f'front rail, {n} of the drawer', stub, APRON, RAIL, X, (0, 0, 1), ((DRAWER / 2 + .002 + stub / 2) * s, y, mid), 26 + s))
    out.append(board('rail above the drawer', DRAWER + .004, UPPER, RAIL, X, Z, (0, y, UNDER - UPPER / 2), 28)); out.append(board('rail below the drawer', DRAWER + .004, LOWER, RAIL, X, Z, (0, y, UNDER - APRON + LOWER / 2), 29))
    for s, n in ((-1, 'left'), (1, 'right')): out.append(board(f'{n} drawer runner', inner + LEG * 2 - .052, .042, .019, Y, X, ((DRAWER / 2 - .012) * s, .0, UNDER - APRON + LOWER - .0105), 31 + s, Edge_wear=.8, detail='Standard')); out.append(board(f'{n} drawer guide', inner + LEG * 2 - .052, .020, .022, Y, X, ((DRAWER / 2 + .012) * s, .0, UNDER - APRON + LOWER + .0115), 34 + s, detail='Standard'))
    # the drawer. Zero is the front of it
    side = TALL - .008; low = DZ - TALL / 2 + side / 2; out.append(board('drawer front', DRAWER - .003, TALL, RAIL, X, Z, (0, y, DZ), 51, 'drawer', Edge_wear=.7, Knocks=.5))
    for s, n in ((-1, 'left'), (1, 'right')):
        out.append(board(f'drawer {n} side', DEEP, side, .012, Y, (0, 0, s), ((DRAWER / 2 - .0015 - .008) * s, FRONT + RAIL + DEEP / 2 - .0004, low), 53 + s, 'drawer'))
        for j in (-1, 1): out.append(nail(f'drawer {n} back nail {(j + 3) // 2}', Y, (0, 0, s), ((DRAWER / 2 - .0034) * s, FRONT + RAIL + DEEP - .0085, low + side * j * .27), j + 3, 'drawer', .028, .006))
    out.append(board('drawer back', DRAWER - .031, side - .013, .013, X, Z, (0, FRONT + RAIL + DEEP - .008, low + .0065), 57, 'drawer')); out.append(board('drawer bottom', DEEP - .002, DRAWER - .029, .008, Y, (-1, 0, 0), (0, FRONT + RAIL + DEEP / 2, DZ - TALL / 2 + .0075), 58, 'drawer', Edge_radius=.001))
    out.append(dict(name='knob', group='Turned part', set=dict(Outline=('object', 'Drawer knob'), Seed=1, Edge_wear=.7), mat={'Sides': 'Oak', 'Ends': 'Oak end grain'}, at=frame(X, Z, (0, FRONT, DZ)), on='drawer')); return out
