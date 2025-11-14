#1 masala

matn=input("Matn kiritinng: ")
fayl=open("foydalanuvchi","w")
print(fayl.writelines(matn))

#2 masala
fayl=open("foydalanuvchi","r")
natija=fayl.read()
print(natija.upper())
fayl.close()

#3 masala

with open("qator","w") as f:
    f.writelines("qator1\n","qator2\n","qator3\n","qator4\n","qator5\n","qator6\n")
with open("qator","r") as f:
    ozgaruvchi=f.readlines()
    print(ozgaruvchi)

#4 masala


#5 masala
with open("qator","a+") as f:
    ozgaruvchi1=f.write("Salom mubina lashara\n")
    ozgaruvchi2=f.read()
    print(ozgaruvchi2)
