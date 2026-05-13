korok = int(input('Adja meg a teljesítendő körök számát!\n'))
fogyasztas = float(input('Adja meg az egy körre eső átlagfogyasztást literben!\n'))
tank = int(input('Adja meg a tank méretét literben!\n'))

szukseges_uzemanyag = fogyasztas*korok
if szukseges_uzemanyag < tank or szukseges_uzemanyag == tank:
    print('A tank elegendő a versenyhez!')
elif szukseges_uzemanyag > tank:
    print(f'A tank NEM elegendő! Még {szukseges_uzemanyag - tank} liter üzemanyag szükséges.')