class Aadhar:
    def __init__(self,name,aadhar_number,dob,finger_print,retina):
        self.name = name
        self.aadhar_number = aadhar_number
        self.dob = dob
        self._finger_print = finger_print
        self.__retina = retina

    def display_userData(self):
        print(f"Retina :{self.__retina},Aadhar number:{self.aadhar_number}")

    def getRetina(self):
        return self.__retina


var=Aadhar("puneeth",805930309898,"18-03-2003",123,345)
var.display_userData()
var.getRetina()
print(var.getRetina())
