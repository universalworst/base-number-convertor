# List of alphabetical and special characters for use in base conversion libraries.
ALPHA = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z", "!", "@", "#", "$", "%", "^", "&"]

def library(base):
    '''Creates a library of values representing each digit from 0 to (base - 1).'''
    extras = []
    for i in range(0, 10):
        extras.append((str(i), str(i)))
    if base > 10:
        for i in range(0, base-10):
            j = str(i+10)
            k = ALPHA[i]
            extras.append((j, k))
    lib = dict(extras)
    return lib

def base_other(num, base):
    '''Converts num from decimal system to base system.'''
    lib = library(base)
    nump = []
    build = []
    for _ in str(num):
        n = next((k for k, v in lib.items() if v == _), None)
        nump.append(int(n))
    while num > 0:
        rem = num % base
        build.append(str(rem))
        num = num // base
    rev = list(reversed(build))
    conv = ""
    for i in range(0, len(rev)):
        n = lib.get(str(rev[i]))
        conv += n
    return conv

def base_ten(num, base):
    '''Convert number to decimal system from base.'''
    lib = library(base)
    nump = []
    build = []
    for _ in str(num):
        n = next((k for k, v in lib.items() if v == _), None)
        nump.append(int(n))
    rev = list(reversed(nump))
    for i in range(0, len(rev)):
        piece = int(rev[i]) * (base ** i)
        build.append(piece)
    conv = sum(build)
    return conv

def full_conversion(num, start_base, end_base):
    '''Convert num from start_base to end_base by passing through functions converting
    num from start_base to base 10, then from base 10 to end_base.'''
    st_base = int(start_base)
    e_base = int(end_base)
    ten = base_ten(num, st_base)
    conv = base_other(ten, e_base)
    return conv