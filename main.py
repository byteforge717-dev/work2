# class Oquvchi:
#     def __init__(self,ism):
#         self.ism=ism
# class Kitob:
#     def __init__(self,nomi):
#         self.nomi=nomi
#         self.oquvchilar=[]
#     def berish(self,oquvchi):
#         self.oquvchilar.append(oquvchi)
#     def qaytar(self,oquvchi):
#         if oquvchi in self.oquvchilar:
#             self.oquvchilar.remove(oquvchi)
#         else:
#             print("Bu kitob sizda emas")
# kitob=Kitob("Python code")
# kitob1=Oquvchi("Xasan")
# kitob2=Oquvchi("Xusan")
# kitob.berish(kitob1)
# kitob.qaytar(kitob1)
# kitob.qaytar(kitob2)
#######################################################
class Shaxs:
    def __init__(self,ism):
        self.ism=ism
class Kutubxonachi(Shaxs):
    def __init__(self,ism,ish_joyi):
        super().__init__(ism)
        self.ish_joyi=ish_joyi
    def kitob_beradi(self):
        print("Kutubxonachi kitob bermoqda")
    def malumot(self):
        return f"{self.ism} - {self.ish_joyi}"
kutubxonachi=Kutubxonachi("Sardor","Milliy kutubxona")
print(kutubxonachi.malumot())
kutubxonachi.kitob_beradi()
