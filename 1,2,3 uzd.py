# 1. Ievadi skaitļus no 1 līdz 15 ieskaitot
for i in range(1,16):
     print(i)

 #Atrast skaitļus no 1 līdz 30,kas dalās ar 4,
 #  un aprēķināt to summu
summa_dalās_ar_4 = 0

print("\nSkaitļi, kas dalās ar 4:")
for i in range(1,31):
    if i % 4 == 0:
        print(i)
      summa_dalās_ar_4 += i                          
                                                                                                      
print("Skaitļu, kas dalās ar 4, summa ir:", summa)

#3 ievadīt 5 skaitļus ,aprēķinaāt to summu,
# kā arī atsevišķi saskaitīt pozitīvos,nefatīvos skAITĻUS UN NULLES
summa = 0 
pozītivo_skaits = 0
negatīvo_skaits = 0
nulļu_skaits = 0

for i in range(5):
    skaitlis = float(input(f"Ievadiet {i +1}.skaitli:"))
    summa += skaitlis

if skaitlis >0:
    pozītivo_skaits += 1
elif skaitlis <0:
    negatīvo_skaits += 1
else:
    nulļu_skaits += 1

print("Ievadīto skaitļu summa:", summa)
print("Pozitīvo skaitļu skaits:", pozitīvo_skaits)
print("Negatīvo skaitļu skaits:", negatīvo_skaits)
print("Nulles skaits:", nulļu_skaits)

