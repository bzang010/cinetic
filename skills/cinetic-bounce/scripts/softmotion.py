"""Type deformation in glyph space. Time is in 60 Hz ticks, height in em."""
import math
import skia as sk
import numpy as np


def arc(t, start, end):
    p = max(0., min(1., (t - start) / (end - start)))
    return 4 * p * (1 - p)


def pulse(t, center, radius):
    return .5 + .5 * math.cos(math.pi * min(1., abs(t-center)/radius))


def pose(t, jump=False):
    """t=0 means takeoff for jump and first contact for a drop."""
    if jump:
        flights = ((0, 30, .67), (37, 56, .275), (61, 73, .094))
        hits = ((-10, 10, .245), (30, 7, .315), (56, 5, .17), (73, 5, .071))
    else:
        flights = ((6, 26, .315), (31, 43, .105))
        hits = ((0, 6, .275), (26, 5, .148), (43, 5, .058))
    lift = squeeze = swing = 0.
    if not jump and t < 0:
        d = min(1., -t/15.)
        lift = .79 * d * (2-d)
        squeeze = -.155 * pulse(t, -3.5, 5.5)
        swing = -.75 * d
    for start, end, height in flights:
        if start < t < end:
            f = (t-start) / (end-start)
            lift = height * arc(t, start, end)
            swing = math.sin(math.pi*f) * (1.3-1.7*f) * (height/.5)**.55
            squeeze = (-.17 * pulse(f, .13, .17) + .045 * pulse(f, .5, .235)
                       - .12 * pulse(f, .88, .13)) * (height/.5)**.55
    for start, duration, amount in hits:
        squeeze += amount * pulse(t, start + duration/2, duration/2)
    return lift, squeeze, swing


def flex(path, t, em, *, jump=False, power=1., side=1.):
    """Return a new outline. Pivot at lower ink edge; compress more at the foot."""
    up, squash, tilt = (a * power for a in pose(t, jump))
    if path.isEmpty() or (up == 0 and squash == 0 and tilt == 0):
        return path
    box = path.computeTightBounds()
    x, y = box.centerX(), box.bottom()
    h = max(1., box.height())
    angle = tilt * side * .115
    cosine, sine = math.cos(angle), math.sin(angle)
    verbs = path.getVerbs()
    if sk.Path.kConic_Verb in verbs:
        # Conic weights belong to the source path. Keep them with an affine transform.
        a, b = (1 + squash*.37), (1 - squash)
        mat = sk.Matrix.MakeAll(a*cosine, -b*sine, x-x*a*cosine+y*b*sine,
                                a*sine, b*cosine, y-em*up-x*a*sine-y*b*cosine, 0, 0, 1)
        result = sk.Path()
        path.transform(mat, result)
        return result
    points = np.array([tuple(p) for p in path.getPoints(path.countPoints())])
    dx, dy = points[:, 0] - x, points[:, 1] - y
    level = np.clip(-dy/h, 0., 1.)
    dx = dx * (1 + squash*(.28 + .19*(1-level))) + h * side * (
        .18*squash*level**2 - .16*tilt*level*(1-level))
    dy = dy * (1 - squash*(1.31-.31*level))
    xs = x + cosine*dx - sine*dy
    ys = y - up*em + sine*dx + cosine*dy
    return sk.Path.Make([sk.Point(a,b) for a,b in zip(xs,ys)], verbs, [], path.getFillType())
