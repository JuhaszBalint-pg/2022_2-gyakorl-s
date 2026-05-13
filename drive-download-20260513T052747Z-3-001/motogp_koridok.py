import random

def gyors_kor(korido):
    if korido < 105 and korido > 0:
        return True
    else:
        return False

gyors_korido = 0    
for i in range(120):
    sim_korido = random.randrange(95 , 120)
    if gyors_kor(sim_korido) == True:
        gyors_korido += 1

print(f'A 120 körből {gyors_korido} volt 105 másodpercnél gyorsabb')
szazalek = gyors_korido/120*100
print(f'Ez az összes kör {szazalek:.2f}%-a')


'''
A 120 körből 52 volt 105 másodpercnél gyorsabb.
Ez az összes kör 43.33%-a.
'''

