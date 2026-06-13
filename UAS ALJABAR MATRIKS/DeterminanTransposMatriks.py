import Indriazan038

A = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matriks A:")
for baris in A:
    print(baris)


det = Indriazan038.determinan(A)
print("\nDeterminan Matriks =", det)


trans = Indriazan038.transpose(A)

print("\nTranspose Matriks:")
for baris in trans:
    print(baris)