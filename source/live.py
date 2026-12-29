"""Sizes that stay adjustable in Blender. A Live number remembers how it was worked out, so it can become a driver on the control object. Imported by the other scripts."""
import math
from mathutils import Matrix, Vector
CONTROLS = {}   # name: (letter, starting value, lowest, highest, kind, tip)


class Live:
    def __init__(self, value, text): self.value, self.text = value, text
    def _with(self, other, sign, back=False):
        a, b = (other, self) if back else (self, other); x, y = number(a), number(b); v = {'+': lambda: x + y, '-': lambda: x - y, '*': lambda: x * y, '/': lambda: x / y}[sign]()
        if sign in '+-' and not isinstance(b, Live) and y == 0: return a
        if sign == '+' and not isinstance(a, Live) and x == 0: return b
        if sign == '*' and not (isinstance(a, Live) and isinstance(b, Live)):   # directions are often 0, 1 or -1
            k, live = (y, a) if isinstance(a, Live) else (x, b)
            if k == 0: return 0.
            if k in (1, -1): return live if k == 1 else -live
        return Live(v, f'({words(a)}{sign}{words(b)})')
    def __add__(self, o): return self._with(o, '+')
    def __radd__(self, o): return self._with(o, '+', True) if not (not isinstance(o, Live) and o == 0) else self
    def __sub__(self, o): return self._with(o, '-')
    def __rsub__(self, o): return self._with(o, '-', True)
    def __mul__(self, o): return self._with(o, '*')
    def __rmul__(self, o): return self._with(o, '*', True)
    def __truediv__(self, o): return self._with(o, '/')
    def __rtruediv__(self, o): return self._with(o, '/', True)
    def __neg__(self): return Live(-self.value, f'(-{self.text})')
    def __abs__(self): return Live(abs(self.value), f'abs({self.text})')
    def __lt__(self, o): return self.value < number(o)
    def __gt__(self, o): return self.value > number(o)
    def __repr__(self): return repr(round(self.value, 6) if isinstance(self.value, float) else self.value)   # so that equal pieces are recognised
    def __float__(self): return float(self.value)


number = lambda v: v.value if isinstance(v, Live) else v
def words(v):
    if isinstance(v, Live): return v.text
    t = f'{v:.6f}'.rstrip('0').rstrip('.') if isinstance(v, float) else str(v); return f'({t})' if v < 0 else t
def least(a, b): return Live(min(number(a), number(b)), f'min({words(a)},{words(b)})')
def most(a, b): return Live(max(number(a), number(b)), f'max({words(a)},{words(b)})')
def whole(v): return Live(math.floor(number(v) + .5), f'floor({words(v)}+0.5)')
def choose(i, n, a, b): return Live(number(a) if i < number(n) else number(b), f'({words(a)} if {i}<{words(n)} else {words(b)})')   # a while i is below n, otherwise b
def when_less(a, b, x, y): return Live(number(x) if number(a) < number(b) else number(y), f'({words(x)} if {words(a)}<{words(b)} else {words(y)})')
WORKED = {}   # sizes worked out from the controls, kept on their own object so each driver stays short
def derive(name, v): v = v if isinstance(v, Live) else Live(v, words(v)); WORKED[name] = v; return Live(v.value, name)
def control(name, letter, value, lo, hi, kind='DISTANCE', tip=''): CONTROLS[name] = (letter, value, lo, hi, kind, tip); return Live(value, letter)


class Place:   # where a piece goes. `live` keeps the sizes adjustable
    def __init__(self, turn, at): self.live = tuple(at); self.matrix = Matrix.Translation([float(v) for v in at]) @ turn
def frame(x, y, at): x, y = Vector(x), Vector(y); return Place(Matrix((x, y, x.cross(y))).transposed().to_4x4(), at)   # with the piece's own X and Y pointing these ways


def add_controls(o):
    for name, (letter, value, lo, hi, kind, tip) in CONTROLS.items(): o[name] = value; o.id_properties_ui(name).update(min=lo, max=hi, soft_min=lo, soft_max=hi, description=tip, default=value, **({'subtype': kind} if isinstance(value, float) else {}))


def drive(owner, path, index, v, root):   # ties one number to the control object
    import re
    f = owner.driver_add(path, index) if index >= 0 else owner.driver_add(path); d = f.driver; d.type = 'SCRIPTED'; text = v.text[1:-1] if v.text.startswith('(') and v.text.endswith(')') and balanced(v.text[1:-1]) else v.text
    if len(text) > 255: raise SystemExit(f'Too long for a driver: {text}')
    for name, (letter, *_) in CONTROLS.items():
        if re.search(rf'\b{letter}\b', text): a = d.variables.new(); a.name = letter; a.type = 'SINGLE_PROP'; a.targets[0].id = root; a.targets[0].data_path = f'["{name}"]'
    for name in WORKED:
        if re.search(rf'\b{name}\b', text): a = d.variables.new(); a.name = name; a.type = 'SINGLE_PROP'; a.targets[0].id = WORKINGS[0]; a.targets[0].data_path = f'["{name}"]'
    d.expression = text
def balanced(t):
    n = 0
    for c in t:
        n += (c == '(') - (c == ')')
        if n < 0: return False
    return n == 0


WORKINGS = []
def add_workings(o, root):
    WORKINGS[:] = [o]
    for name, v in WORKED.items(): o[name] = float(v.value)
    for name, v in WORKED.items(): drive(o, f'["{name}"]', -1, v, root)
