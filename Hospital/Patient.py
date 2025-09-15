from random import choice
class Patient:

    def __init__(self, first_name, surname, age, mobile, postcode):
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__doctor = 'None'
        self.__symptom = choice(['illness','Difficulty Breathing','Chest pain'])
    def full_name(self) :
       return f"{self.__first_name} {self.__surname}"


    def get_doctor(self) :
        return self.__doctor

    def link(self, doctor):
        self.__doctor = doctor

    def print_symptoms(self):
          return self.__symptom
    
    def set_symptom(self, symptom):
        self.__symptom = symptom

    def first_name(self):
        return self.__first_name

    def get_surname(self):
        return self.__surname

    def get_age(self):
        return self.__age

    def get_mobile(self):
        return self.__mobile

    def get_postcode(self):
        return self.__postcode

    def get_symptom(self):
        return self.__symptom


    def __str__(self):
        return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__postcode:^10}'
