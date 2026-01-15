import pickle


class Record:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __repr__(self):
        return f"{self.name}: {self.phone}"


class AddressBook:
    def __init__(self):
        self.records = {}

    def add_record(self, record):
        self.records[record.name] = record

    def __repr__(self):
        if not self.records:
            return "Адресна книга порожня"
        return "\n".join(str(record) for record in self.records.values())


def save_data(book, filename="addressbook.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename="addressbook.pkl"):
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()


def main():
    book = load_data()
    print("Адресна книга завантажена")
    print(book)

    while True:
        command = input("\nКоманда (add / exit): ").strip().lower()

        if command == "add":
            name = input("Ім'я: ")
            phone = input("Телефон: ")
            record = Record(name, phone)
            book.add_record(record)
            print("Контакт додано")

        elif command == "exit":
            save_data(book)
            print("Дані збережено. До побачення!")
            break

        else:
            print("Невідома комманда")


if __name__ == "__main__":
    main()
