import sys


def read_record():
    sensor = input("Датчик: ").strip()
    room = input("Помещение: ").strip()
    try:
        temperature = int(input("Температура: "))
    except ValueError:
        print("Ошибка: температура должна быть целым числом")
        return None
    if not sensor or not room:
        print("Ошибка: заполните датчик и помещение")
        return None
    if not -100 <= temperature <= 100:
        print("Ошибка: допустима температура от -100 до 100")
        return None
    return {"sensor": sensor, "room": room, "temperature": temperature}


def sort_records(records):
    return sorted(records, key=lambda record: record["room"].casefold())


def select_records(records, sensor):
    return [record for record in records if record["sensor"] == sensor]


def display_records(records):
    if not records:
        print("Список измерений пуст")
        return
    for number, record in enumerate(records, start=1):
        print(
            f"{number}. Датчик: {record['sensor']}, помещение: {record['room']}, "
            f"температура: {record['temperature']} °C"
        )


def display_help():
    print("add — добавить измерение")
    print("list — вывести список по помещениям")
    print("select ДАТЧИК — вывести измерения датчика")
    print("help — показать команды")
    print("exit — завершить работу")


def main():
    records = []
    display_help()

    while True:
        parts = input("Команда: ").split(maxsplit=1)
        if parts:
            parts[0] = parts[0].casefold()

        match parts:
            case []:
                continue
            case ["exit"]:
                return 0
            case ["add"]:
                record = read_record()
                if record is not None:
                    records.append(record)
                    records = sort_records(records)
            case ["list"]:
                display_records(records)
            case ["select", sensor]:
                if not records:
                    display_records(records)
                    continue
                selected = select_records(records, sensor.strip())
                if selected:
                    display_records(selected)
                else:
                    print("Измерения этого датчика не найдены")
            case ["select"]:
                print("Ошибка: укажите идентификатор датчика")
            case ["help"]:
                display_help()
            case _:
                print("Неизвестная команда или неверное число аргументов")


if __name__ == "__main__":
    sys.exit(main())
