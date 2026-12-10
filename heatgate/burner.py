from .carriers import check_number

def program(number):
    row, column = divmod(check_number(number), 8)
    return (1 << row) | (1 << (8 + column))
