def hanoi(n, src, dst, aux):
    if type(n) is not int:
        raise TypeError("Число дисков должно быть целым")
    if not 0 <= n <= 10:
        raise ValueError("Допустимо от 0 до 10 дисков")
    if not all(isinstance(rod, str) for rod in (src, dst, aux)):
        raise TypeError("Названия стержней должны быть строками")
    if len({src, dst, aux}) != 3:
        raise ValueError("Названия стержней должны различаться")

    moves = []

    def move(count, source, target, spare):
        if count == 0:
            return
        move(count - 1, source, spare, target)
        moves.append((count, source, target))
        move(count - 1, spare, target, source)

    move(n, src, dst, aux)
    return moves


def main():
    for n in (0, 1, 2, 3, 10):
        moves = hanoi(n, "A", "C", "B")
        print(f"Дисков: {n}, ходов: {len(moves)}")
        if n <= 3:
            print(moves)

    for n in (-1, 11, 2.5):
        try:
            hanoi(n, "A", "C", "B")
        except (TypeError, ValueError) as error:
            print(f"{n}: {type(error).__name__}")


if __name__ == "__main__":
    main()
