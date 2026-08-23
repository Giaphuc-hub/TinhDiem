s=input("nhap ten hoc sinh")
t,v=map(int,input("nhap diem toan va van").split())
dtb=(t+v)/2
print("diem trung binh 2 mon la:",dtb)
a=int(input("nhap diem anh"))
dtb2=(t+v+a)/2
print("diem trung 3 mon la:",dtb2)
if dtb2>=9:
    print("gioi")
elif 7<=dtb2<8:
    print("kha")
elif 5<=dtb2<7:
    print("trung binh")
else:
    print("yeu")