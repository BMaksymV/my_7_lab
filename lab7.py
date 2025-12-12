def print_matrix(matrix, message="Матриця:"):
    print(f"\n{message}")
    for row in matrix:
        for x in row:
            print(f"{x:4d}", end="  ")
        print()

def sort_row_recursively(row, n):
    if n <= 1:
        return

    for i in range(n - 1):
        if row[i] > row[i + 1]:
            row[i], row[i + 1] = row[i + 1], row[i]
    
    sort_row_recursively(row, n - 1)

def sort_rows_manual(matrix):
    for row in matrix:
        sort_row_recursively(row, len(row))

def get_column_minimums(matrix):
    if not matrix:
        return []
    rows = len(matrix)
    cols = len(matrix[0])
    min_values = []
    for j in range(cols):
        current_min = matrix[0][j]
        for i in range(1, rows):
            if matrix[i][j] < current_min:
                current_min = matrix[i][j]
        min_values.append(current_min)
    return min_values

def calculate_F(values):
    product = 1
    for val in values:
        product *= val
    return product

if __name__ == "__main__":
    A = [
        [34, -8, 27, 7, 12],
        [-5, 23, 45, 67, -2],
        [13, -12, 34, -3, 25],
        [17, 56, -6, 17, 21],
        [0, 15, 4, 9, -14]
    ]

    print_matrix(A, "Початкова матриця:")

    sort_rows_manual(A) 
    print_matrix(A, "Матриця після ручного сортування (рекурсія, L2):")

    fi_values = get_column_minimums(A)
    print("\nЗначення fi (мінімуми у стовпцях):")
    print(fi_values)

    result_F = calculate_F(fi_values)
    print(f"Результат F (добуток всіх fi): {result_F}")
    print("Sort end")
    print("")


class RequestNode:
    def __init__(self, request_id, description):
        self.request_id = request_id  
        self.description = description 
        self.next = None  

class ServerQueue:
    def __init__(self):
        self.head = None  
        self.tail = None 

    def new_request(self, req_id, desc):
        new_node = RequestNode(req_id, desc)
        
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        
        print(f"Запит номер:{req_id} ('{desc}') додано в чергу.")

    def process_next(self):
        if self.head is None:
            print(" Черга порожня. Немає запитів для обробки.")
            return

        current_request = self.head
        print(f"ОБРОБКА: Запит #{current_request.request_id} ({current_request.description})   Виконано.")

        self.head = self.head.next

        if self.head is None:
            self.tail = None

    def show_queue(self):
        if self.head is None:
            print("\n Черга на сервері порожня.\n")
            return

        print("\n    Поточна черга запитів    ")
        current = self.head
        while current:
            print(f"[ID: {current.request_id} | {current.description}]", end=" -> ")
            current = current.next
        print("None\n ")

if __name__ == "__main__":
    print("Server start")

    server = ServerQueue()

    server.new_request(101, "Авторизація користувача A")
    server.new_request(102, "Завантаження сторінки")
    server.new_request(103, "Збереження даних")

    server.show_queue()

    server.process_next()

    server.new_request(104, "Вихід із системи")

    server.show_queue()

    server.process_next()
    server.process_next()
    server.process_next() 
    server.process_next() 