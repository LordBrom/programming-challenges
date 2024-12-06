
def parse_input(data):
    pages = {}
    books = []
    line = data.pop(0)
    while line != "":
        lSplit = line.split("|")
        if not lSplit[0] in pages:
            pages[lSplit[0]] = []
        pages[lSplit[0]].append(lSplit[1])
        line = data.pop(0)

    line = data.pop(0)
    while line != "":
        books.append(line.split(","))
        if len(data) > 0:
            line = data.pop(0)
        else:
            line = ""
    return pages, books

def is_book_ordered(book, pages):
    for i in range(len(book)):
        page_num = book[i]
        if page_num in pages:
            for j in range(i):
                if book[j] in pages[page_num]:
                    return False
    return True

def order_book(book, pages):
    changed = False
    for i in range(len(book)):
        page_num = book[i]
        if page_num in pages:
            for j in range(i):
                if book[j] in pages[page_num]:
                    to_move = book.pop(i)
                    book.insert(j, to_move)
                    changed = True
                    break

    return book, changed


def part1(data, test=False) -> str:
    result = 0
    pages, books = parse_input(data)

    for book in books:
        if is_book_ordered(book, pages):
            result += int(book[len(book) // 2])

    return str(result)


def part2(data, test=False) -> str:
    result = 0
    pages, books = parse_input(data)

    for book in books:
        if not is_book_ordered(book, pages):
            changed = True
            while changed:
                ordered_book, changed = order_book(book, pages)
            result += int(ordered_book[len(ordered_book) // 2])
    return str(result)
