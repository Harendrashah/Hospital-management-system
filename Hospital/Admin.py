import pwinput
from Doctor import Doctor


class Admin:

    def __init__(self, username, password, address):
        self.__username = username
        self.__password = password
        self.__address =  address

    def view(self,a_list):
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self) :
        print("-----Login-----")
        username = input('Enter the username: ')
        password = pwinput.pwinput(prompt='Enter the password: ', mask='*')
        if self.__username == username and self.__password == password:
            return True
        else:
            return False

    def find_index(self,index,doctors):
        if index in range(0,len(doctors)):
            return True
        else:
            return False
            
    def get_doctor_details(self) :
        name = input('Enter name of doctor: ')
        surname = input('Enter surname of doctor: ')
        specialty = input("Enter Doctor's specialty: ")
        return name,surname,specialty
        

    def doctor_management(self, doctors):
        print("-----Doctor Management-----")
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        op = input("option: ")
        if op == '1':
            print("-----Register-----")
            print('Enter the doctor\'s details:')
            first_name,surname,specialty = self.get_doctor_details()
            name_exists = False
            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print('Name already exists.')
                    name_exists = True
                    break

            if not name_exists:
                doctor = Doctor(first_name, surname, specialty)
                doctors.append(doctor)
                print('Doctor registered.')


        elif op == '2':
            print("-----List of Doctors-----")
            self.view(doctors)

        
        elif op == '3':
            while True:
                print("-----Update Doctor`s Details-----")
                print('ID |          Full name           |  Specialty')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    doctor_index=self.find_index(index,doctors)
                    if doctor_index!=False:            
                        break 
                    else:
                        print("Doctor not found")
                except ValueError: 
                    print('The ID entered is incorrect')
            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Specialty')
            try:
                op = int(input('Input: ')) 

                if op == 1:
                    doctors[index].set_first_name(input("Enter first name: "))
                elif op == 2: 
                    doctors[index].set_surname(input("Enter surname name: "))
                elif op == 3:
                    doctors[index].set_specialty(input("Enter specialty: "))
                else:
                    print("Option not found")
            except:
                print("Enter correct integer")
        elif op == '4':
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Specialty')
            self.view(doctors)

            doctor_index = input('Enter the ID of the doctor to be deleted: ')
            try:
                index = int(doctor_index) - 1
                index_to_be_deleted =self.find_index(index,doctors)
                if index_to_be_deleted != False:
                    doctors.pop(index)
                else:  
                    print('The id entered is incorrect')
            except:
                print("The index entered is incorrect")
        else:
            print('Invalid operation chosen. Check your spelling!')


    def view_patient(self, patients):
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):

        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)
        patient_index = input('Please enter the patient ID: ')
        try:
            patient_index = int(patient_index) -1
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return

        except ValueError: 
            print('The id entered is incorrect')
            return

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        patients[patient_index].print_symptoms() 

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Specialty   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
           
            doctor_index = int(doctor_index) -1
            if self.find_index(doctor_index,doctors)!=False:
                doctors[doctor_index].add_patient(patients[patient_index])
                patients[patient_index].link(doctors[doctor_index].full_name())
                self.set_appointment(doctor_index, doctors)
                print('The patient is now assign to the doctor.')            
            else:
                print('The id entered was not found.')
        except ValueError: 
            print('The id entered is incorrect')


    def discharge(self, patients, discharge_patients):
        print("-----Discharge Patient-----")
        patient_index = input('Please enter the patient ID: ')
        try:
            patient_index = int(patient_index) -1
            if self.find_index(patient_index, patients) == False:
                print('The id entered was not found.')
                return
            else:
                if self.find_index(patient_index,patients)!=False:
                    discharge_patients.append(patients[patient_index])
                    patients.pop(patient_index)

        except ValueError:
            print('The id entered is incorrect')
            return

    def view_discharge(self, discharged_patients):
        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(discharged_patients)

    def update_details(self):
        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        try:
            op = int(input('Input: '))
        except:
            print("Invalid ID")
            return

        if op == 1:
            username = input('Enter the new username: ')
            self.__username = username
        elif op == 2:
            password = input('Enter the new password: ')
            if password == input('Enter the new password again: '):
                self.__password = password

        elif op == 3:
            address = input('Enter the new Address: ')
            self.__address = address

        else:
            print('The choice entered was incorrect.')

    def add_patient(self, patients):
        name = input("Enter your name: ")
        surname = input("Enter surname: ")
        age = input("Enter age: ")
        phone = input("Enter phone: ")
        postcode = input("Enter postcode: ") 
        patients.append(patients(name, surname, age, phone, postcode))
        
    def set_appointment(self, doctor_index, doctors):      
        date = input("Enter month and date (eg: Feb,14): ")
        doctors[doctor_index].add_appointment(f'{date}')

    def print_appointments(self, doctors):
        print('---------Patients Details----------')
        for i in doctors:
            i.view_patients_record()


    def save_to_file(self, patients, doctors, discharged_patients):
        try:
            file_patients = open(r"D:\file_patients.txt", 'w')
            file_doctors = open(r"D:\file_doctors.txt", 'w')
            file_discharged_patients = open(r"D:\file_discharged_patients.txt", 'w')
            file_admin = open(r"D:\file_admin.txt", 'w')
        except:
            print("Error saving to file")
        else:
            for i in patients:
                file_patients.write(f'{i.first_name()},{i.get_surname()},{i.get_age()},{i.get_mobile()},{i.get_postcode()},{i.get_doctor()},{i.get_symptom()}\n')

            for i in doctors:
                file_doctors.write(f'{i.get_first_name()},{i.get_surname()},{i.get_specialty()},\n')

            for i in discharged_patients:
                file_discharged_patients.write(f'{i.first_name()},{i.get_surname()},{i.get_age()},{i.get_mobile()},{i.get_postcode()},{i.get_doctor()},{i.get_symptom()}\n')

            file_admin.write(f'{self.__username},{self.__password},{self.__address}')

            file_patients.close()
            file_doctors.close
            file_discharged_patients.close()
            file_admin.close()

    def read_from_file(self, patients, doctors, discharged_patients):
        try:
            file_patients = open(r"D:\file_patients.txt", 'r')
            file_doctors = open(r"D:\file_doctors.txt", 'r')
            file_discharged_patients = open(r"D:\file_discharged_patients.txt", 'r')
            file_admin = open(r"D:\file_admin.txt", 'r')
        except:
            print("Error saving to file")
        else:
            records = []
            record = file_patients.readline()
            while record != "":
                records = record.split(",")
                del records[-1]
                patients.append(patients(records[0],records[1],records[2],records[3],records[4]))
                patients[-1].link(records[5])
                patients[-1].set_symptom(record[6])
                record = file_patients.readline()

            record = file_doctors.readline()
            while record != "":
                records = record.split(",")
                del records[-1]
                doctors.append(Doctor(records[0],records[1],records[2]))
                record = file_doctors.readline()

            record = file_discharged_patients.readline()
            while record != "":
                records = record.split(",")
                del records[-1]
                discharged_patients.append(patients(records[0],records[1],records[2],records[3],records[4]))
                discharged_patients[-1].link(records[5])
                patients[-1].set_symptom(record[6])
                record = file_discharged_patients.readline()

            record = file_admin.readline()
            if record != '':
                records = record.split(",")
                self.__username = records[0]
                self.__password = records[1]
                self.__address = records[2]

            file_patients.close()
            file_doctors.close
            file_discharged_patients.close()
            file_admin.close()
        
    def group(self, patients):
        self.__record = []
        self.view(patients)
        family_name = input('Enter family name:')
        lst = []
        lst.append(family_name)
        for i in patients:
            name = i.full_name().split(" ")
            if name[1] == family_name:
                lst.append(i)
        self.__record.append(lst)


    
    def display_group(self):
        try:
            for i in self.__record:
                print(i[0], "Family")
                self.view(i[1:])
                print("------------------------")
        except:
            print("Please call groupS first!")

  