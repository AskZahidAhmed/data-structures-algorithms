from typing import Type


class Array:
    def __init__(self, size: int, dtype: Type = int) -> None:
        if size <= 0:
            raise ValueError("Size of array must be greater than 0.")

        self.size = size
        self.dtype = dtype
        self.items = [dtype(0)] * size

    def __str__(self) -> str:
        return " ".join(str(item) for item in self.items)

    def __len__(self) -> int:
        return self.size

    def __getitem__(self, index: int):
        self._validate_index(index)
        return self.items[index]

    def __setitem__(self, index: int, value) -> None:
        self._validate_index(index)
        self.items[index] = self.dtype(value)

    def _validate_index(self, index: int) -> None:
        if not 0 <= index < self.size:
            raise IndexError("Array index out of range.")

    def search(self, key):
        for index, value in enumerate(self.items):
            if value == key:
                return index
        return -1

    def insert(self, value, position: int) -> None:
        self._validate_index(position)

        for i in range(self.size - 1, position, -1):
            self.items[i] = self.items[i - 1]

        self.items[position] = self.dtype(value)

    def delete(self, position: int) -> None:
        self._validate_index(position)

        for i in range(position, self.size - 1):
            self.items[i] = self.items[i + 1]

        self.items[self.size - 1] = self.dtype(0)


def main():
    array = Array(10, int)

    array.insert(2, 2)
    array.insert(3, 1)
    array.insert(4, 7)

    print("Array:", array)
    print("Length:", len(array))


if __name__ == "__main__":
    main()
