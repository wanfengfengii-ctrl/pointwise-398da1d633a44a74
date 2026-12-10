def identify(image):
    if image == 0:
        return []
    rows = [i for i in range(8) if image & (1 << i)]
    columns = [i for i in range(8) if image & (256 << i)]
    if image >> 16 or not (1 <= len(rows) <= 2 and 1 <= len(columns) <= 2):
        raise ValueError('unrecognized exposure')
    size = max(len(rows), len(columns))
    return [8 * rows[i % len(rows)] + columns[i % len(columns)] for i in range(size)]
