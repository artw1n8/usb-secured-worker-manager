import os

def is_usb_connected(drive_letter):
    return os.path.exists(f'{drive_letter}:/')

class Address:
    def __init__(self, index, country, region, area, town, street, home, kv):
        self.index = index
        self.country = country
        self.region = region
        self.area = area
        self.town = town
        self.street = street
        self.home = home
        self.kv = kv

class Worker:
    def __init__(self, famili, name, surname, address, nationality, dateOfBirth, numberDepartment,
                 personalNumber, education, yearOfEmployment):
        self.famili = famili
        self.name = name
        self.surname = surname
        self.address = address
        self.nationality = nationality
        self.dateOfBirth = dateOfBirth
        self.numberDepartment = numberDepartment
        self.personalNumber = personalNumber
        self.education = education
        self.yearOfEmployment = yearOfEmployment

    def output(self):
        return (f"Работник: \n фамилия {self.famili} \n имя {self.name} \n отчество {self.surname} \n"
                f"Адрес: {self.address.index}, {self.address.country}, {self.address.region}, "
                f"{self.address.area}, {self.address.town}, "
                f"{self.address.street}, {self.address.home}, {self.address.kv} \n"
                f"Национальность: {self.nationality} \n Дата рождения: {self.dateOfBirth} \n № цеха: {self.numberDepartment} "
                f"\n Табельный номер {self.personalNumber} \n Образование {self.education} "
                f"\n Год поступления на работу {self.numberDepartment}")


if is_usb_connected('E'):
    print("Флешка подключена!")
    while True:
        print("1 - Ввод данных")
        print("2 - Запись в файл")
        print("3 - Выход")
        n = int(input("Выбор: "))
        if n == 1:
            print("Ввод данных о работнике: ")
            famili = (input("Фамилия: "))
            name = (input("Имя: "))
            surname = (input("Отчество: "))

            print("Ввод данных о адресе работника: ")
            index = (input("Почтовый индекс: "))
            country = (input("Страна: "))
            region = (input("Область: "))
            area = (input("Район: "))
            town = (input("Город: "))
            street = (input("Улица: "))
            home = int(input("Дом: "))
            kv = int(input("Квартира: "))

            print("Ввод дополнительной информации: ")
            nationality = (input("Национальность: "))
            dateOfBirth = (input("Дата рождения: "))
            numberDepartment = int(input("№ цеха: "))
            personalNumber = int(input("Табельный номер: "))
            education = (input("Образование: "))
            yearOfEmployment = int(input("Год поступления на работу: "))

            worker = Worker(famili, name, surname, Address(index,country, region, area, town, street, home ,kv),
                            nationality, dateOfBirth, numberDepartment, personalNumber,education, yearOfEmployment)
        elif n == 2:
            file = open('res.txt', 'w', encoding='utf-8')
            file.write(worker.output())
            file.close()
        else:
            print("Выход")
            break
else:
    print("Флешка не подключена")


