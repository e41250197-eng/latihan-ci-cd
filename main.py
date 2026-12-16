def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def bagi(a, b):
    if b == 0:
        raise ValueError("pembagi tidak boleh nol")
    return a / b


def pangkat(a, b):
    return a**b
