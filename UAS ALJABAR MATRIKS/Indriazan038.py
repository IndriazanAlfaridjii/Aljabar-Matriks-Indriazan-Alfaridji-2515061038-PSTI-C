def determinan(m):
    det = (
        m[0][0] * ((m[1][1] * m[2][2]) - (m[1][2] * m[2][1]))
        - m[0][1] * ((m[1][0] * m[2][2]) - (m[1][2] * m[2][0]))
        + m[0][2] * ((m[1][0] * m[2][1]) - (m[1][1] * m[2][0]))
    )
    return det


def transpose(m):
    hasil = []

    for i in range(3):
        baris = []
        for j in range(3):
            baris.append(m[j][i])
        hasil.append(baris)

    return hasil