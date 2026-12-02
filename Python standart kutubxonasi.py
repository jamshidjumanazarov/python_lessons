from datetime import date
bugun = date.today()
for i in range(10):
    sana = date.fromordinal(bugun.toordinal() + i * 14)
    print(sana)


from datetime import date
bugun = date.today()
ramazon_hayiti = date(2027, 3, 10)
qurbon_hayiti = date(2027, 5, 17)
print("Ramazon hayitigacha:",
      (ramazon_hayiti - bugun).days, "kun qoldi")
print("Qurbon hayitigacha:",
      (qurbon_hayiti - bugun).days, "kun qoldi")

from datetime import date
def yoshni_hisobla(tugilgan_yil, tugilgan_oy, tugilgan_kun):
    bugun = date.today()
    yil = abs(bugun.year - tugilgan_yil)
    oy = abs(bugun.month - tugilgan_oy)
    kun = abs(bugun.day - tugilgan_kun)
    return yil, oy, kun
natija = yoshni_hisobla(2007, 3, 31)
print(f"{natija[0]} yil, {natija[1]} oy, {natija[2]} kun")


import re
telefon = input("Telefon raqamingizni kiriting: ")
andoza = r"^\+998\d{9}$"
if re.match(andoza, telefon):
    print("Telefon raqami to'g'ri!")
else:
    print("Telefon raqami noto'g'ri!")

import re
matn = """
Bugungi kunda internet turli bilim va ma'lumotlarni olishning eng muhim vositalaridan biri hisoblanadi.
Python dasturlash tili: https://www.python.org
Django: https://www.djangoproject.com
W3Schools: https://www.w3schools.com
GitHub: https://github.com
PostgreSQL: https://www.postgresql.org
Real Python: https://realpython.com
Figma: https://www.figma.com
Stack Overflow: https://stackoverflow.com
React: https://react.dev
"""
def saytlarni_ajrat(matn):
    andoza = r'https?://[^\s\]\)>"\'<]+'
    saytlar = re.findall(andoza, matn)
    return saytlar
natija = saytlarni_ajrat(matn)
for sayt in natija:
    print(sayt)