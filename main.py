# 1.1 dan 20 gacha sonlarni chiqarish, lekin 15 ga yetganda to‘xtash (break).
for tuyacha in range(1,20,1):
    print(tuyacha)
    if tuyacha==15:
        break

#  2.Foydalanuvchidan 5 ta son olib, musbatlarini chiqarish, manfiylarini o‘tkazib yuborish (continue). 
for tuya in range(5):
    tuya = int(input(f"{tuya+1}Son kiriting: "))
    if tuya >0:
        print(tuya)
    else:
        continue

# 3.Matndagi faqat undosh harflarni chiqarish (for + if + continue). 
hi=input("Matnni kriting:")
undosh="qwrtypsdfghjklzxcvbnmQWRTYPSDFGHJKLZXCVBNM"
for qol in hi:
  if qol in undosh:
    print (qol)
  else:
    continue  

# 4.Foydalanuvchidan son olib, 7 ga bo‘linadigan birinchi sonni topish (break).
son=int(input("Son kiriting: "))
for hand in range(son, -1,-1):
    if hand % 7 == 0:
        print(hand)
        break

#  5.Ro‘yxatda manfiy son uchraganda siklni to‘xtatish (break).
sonlar=[1,3,1,2,7,4,34,-0,-888,-786,6756,-9345,]
for qol in sonlar:
    if qol>0:
        print(qol)
    else:
        continue