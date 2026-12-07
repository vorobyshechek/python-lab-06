from copy import deepcopy


def measurement_labels(data):
    return list(map(lambda record: f"{record['sensor']}: {record['value']:.1f}", data))


def check_labels(data):
    labels = []
    for record in data:
        value = format(record["value"], ".1f")
        labels.append(record["sensor"] + ": " + value)
    return labels


def main():
    cases = (
        [{"sensor": "T1", "value": 2}, {"sensor": "T2", "value": 12.26}],
        [],
        [{"sensor": "T1", "value": 2}],
        [{"sensor": "T", "value": 2}, {"sensor": "T", "value": 2}],
        [{"sensor": "L", "value": -1000000}, {"sensor": "H", "value": 1000000}],
        [{"sensor": " T0 ", "value": 0}, {"sensor": "T1", "value": -1.26}],
    )
    for data in cases:
        original = deepcopy(data)
        labels = measurement_labels(data)
        print(f"Данные: {data}")
        print(f"Подписи: {labels}")
        print(f"Проверка: {labels == check_labels(data) and data == original}")


if __name__ == "__main__":
    main()
