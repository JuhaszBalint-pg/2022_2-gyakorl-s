class Pilotak:
    def __init__(self, name, team, country, race_num, points):
        self.name = name
        self.team = team
        self.country = country
        self.race_num = int(race_num)
        self.points = int(points)

pilotak = []
with open('drive-download-20260513T052747Z-3-001\pilottak.txt', 'r', encoding='utf-8') as forrasfajl:
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        pilota = Pilotak(adatok[0], adatok[1], adatok[2], adatok[3], adatok[4])
        pilotak.append(pilota)

print(f'3.2. feladat: Az állományban {len(pilotak)} pilóta adatai szerepelnek.')


max_pontok = pilotak[0]
print('3.3 feladat: a legtöbb pontot szerző pilóta adatai:')
for pilota in pilotak:
    if pilota.points > max_pontok.points:
        max_pontok = pilota

print(f'Név: {max_pontok.name}\nCsapat: {max_pontok.team}\nNemzetiség: {max_pontok.country}\nRajtszám: {max_pontok.race_num}\npontszám: {max_pontok.points}')

user_i = input('3.4. feladat: Írjon be egy csapatnevet:')
search_pilotak = []
for pilota in pilotak:
    if pilota.team == user_i:
        search_pilotak.append(pilota.name)

print(f'A {user_i} pilótai:\n\t{search_pilotak[0]}\n\t{search_pilotak[1]}')

print('3.5. feladat: A spanyol pilóták átlagos pontszáma')
spanyol_pontok = 0
spanyol_pilotak = 0
for pilota in pilotak:
    if pilota.country == 'spanyol':
        spanyol_pontok += pilota.points
        spanyol_pilotak += 1
atlag_pontok = spanyol_pontok/spanyol_pilotak
print(f'A spanyol pilóták átlagos pontszáma {atlag_pontok:.2f} pont.')