#1-misol
sonlar = [1, 2, 3, 4, 5]
kvadratlar = list(map(lambda x: x**2, sonlar))
print(kvadratlar)

#2-misol
sonlar = [-2, -1, 0, 1, 2, 3, 4]
musbat_ikki = list(map(lambda x: x*2, filter(lambda x: x > 0, sonlar)))
print(musbat_ikki)

#3-misol
satrlar = ["salom", "dunyo", "python"]
katta = list(map(lambda s: s.upper(), satrlar))
print(katta)

#4-misol
sonlar = [3, 5, 9, 12, 14, 18]
uchga = list(filter(lambda x: x % 3 == 0, sonlar))
print(uchga)

#5-misol
from math import gcd
ebob = lambda a, b: gcd(a, b)
print(ebob(12, 18))

