
def mafuta_256(message):
    p = 4294967291

    # état initial
    s0 = 0x12345
    s1 = 0x6789A
    s2 = 0xBCDEF
    s3 = 0x13579
    s4 = 0x2468A
    s5 = 0xFEDCB

    # conversion du message
    data = []
    for c in message:
        data.append(ord(c))

    # padding
    data.append(1)
    while len(data) % 3 != 0:
        data.append(0)

    def permutation():
        nonlocal s0, s1, s2, s3, s4, s5

        for r in range(8):
            c = 17 + 29 * r + 7 * r * r

            u0 = (s0 + s1 * s1 + s3 * s5 + c) % p
            u1 = (3 * s1 + s2 * s2 + s4 * s0 + c) % p
            u2 = (5 * s2 + s3 * s3 + s5 * s1 + c) % p
            u3 = (7 * s3 + s4 * s4 + s0 * s2 + c) % p
            u4 = (11 * s4 + s5 * s5 + s1 * s3 + c) % p
            u5 = (13 * s5 + s0 * s0 + s2 * s4 + c) % p

            s0, s1, s2, s3, s4, s5 = (
                u2,
                u5,
                u1,
                u4,
                u0,
                u3
            )

    # absorption
    for i in range(0, len(data), 3):
        a = data[i]
        b = data[i + 1]
        c = data[i + 2]

        s0 = (s0 + a) % p
        s1 = (s1 + b) % p
        s2 = (s2 + c) % p

        s3 = (s3 + a * a + b) % p
        s4 = (s4 + b * b + c) % p
        s5 = (s5 + c * c + a) % p

        permutation()

    # phase squeeze 256 bits
    sortie = []

    for k in range(8):
        mot = (
            s0
            + 3 * s1
            + 5 * s2
            + 7 * s3
            + 11 * s4
            + 13 * s5
            + k
        ) % p

        sortie.append(mot)

        permutation()

    # conversion hexadécimale
    h = ""

    for x in sortie:
        bloc = hex(x)[2:]

        while len(bloc) < 8:
            bloc = "0" + bloc

        h += bloc

    return h
