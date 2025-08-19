class Magical_contact:
    def __init__(self,name,email,phone_number):
        self.__name =name
        self.__email=email
        self.__phone_number=phone_number
    def get_name(self):
        return self.__name
    def get_email(self):
        return self.__email
    def get_phone_number(self):
        return self.__phone_number
    def set_email(self,email):
        self.__email=email
    def set_phone_number(self,phone_number):
        self.__phone_number=phone_number
    def describe(self):
        print(f"name: {self.__name} email: {self.__email}phone_number: {self.__phone_number}")
class Wizard_or_witch(Magical_contact):
    def __init__(self,name,email,phone_number,wand,house):
        super().__init__(name,email,phone_number)
        self.__wand=wand
        self.__house=house
        houses=["gryfindor","hufflepuff","ravenclaw","slytherin"]
        if house in houses:
            None
        else:
            print("value error")
    def get_wand(self):
        return f"{self.__wand['length']} ,{self.__wand['core']},{self.__wand['wood']}"
    def get_house(self):
        return self.__house
    def describe(self):
        print(f"name:{self.get_name()} email:{self.get_email()}phone_number:{self.get_phone_number()}wand:{self.__wand}house:{self.__house}")
class Magical_creature(Magical_contact):
    def __init__(self,name,email,phone_number,species,is_tame):
        super().__init__(name,email,phone_number)
        self.__species=species
        self.__is_tame=is_tame
    def get_species(self):
        return self.__species
    def is_tame (self):
        if self.__is_tame==True:
            return True
        else:
            return False
    def describe(self):
        print(f"name: {self.get_name()}email:{self.get_email()} phone_number:{self.get_phone_number()}species:{self.__species}tame:{self.__is_tame}")
class Magical_contact_book:
    def __init__(self):
        self.__contacts=[]
    def add_contact(self,contact):
        self.__contacts.append(contact)
    def list_contact(self):
        for contact in self.__contacts:
            contact.describe()
            print("")
    def find_contact(self,name):
        for contact in self.__contacts:
            if contact.get_name()==name:
             contact.describe()
g=Magical_contact_book()
saji=Magical_creature("saji","saji@mail","012233","hipoogrif",True)
g.add_contact(saji)
g.list_contact()
g.find_contact("saji")




        


