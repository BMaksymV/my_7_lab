class RequestNode:
    """
    Represents a single request node in the linked list.

    :param request_id: Unique identifier for the request.
    :param description: A brief description of the request task.
    """
    def __init__(self, request_id, description):
        self.request_id = request_id  
        self.description = description 
        self.next = None  

class ServerQueue:
    """
    A Queue implementation using a Singly Linked List to manage server requests.
    Follows FIFO (First-In, First-Out) logic.
    """
    def __init__(self):
        """
        Initializes an empty server queue.
        """
        self.head = None  
        self.tail = None 
    def new_request(self, req_id, desc):
        """
        Adds a new request to the end of the queue (Enqueue).

        :param req_id: The ID of the request to add.
        :param desc: The description of the request.
        """
        new_node = RequestNode(req_id, desc)
        
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        
        print(f"Запит номер:{req_id} ('{desc}') додано в чергу.")

    def process_next(self):
        """
        Removes and processes the request at the front of the queue (Dequeue).
        
        Prints a message indicating the request is processed.
        If the queue is empty, prints a warning.
        """
        if self.head is None:
            print(" Черга порожня. Немає запитів для обробки.")
            return

        current_request = self.head
        print(f"ОБРОБКА: Запит #{current_request.request_id} ({current_request.description})   Виконано.")

        self.head = self.head.next

        if self.head is None:
            self.tail = None

    def show_queue(self):
        """
        Traverses and displays all pending requests in the queue.
        """
        if self.head is None:
            print("\n Черга на сервері порожня.\n")
            return

        print("\n    Поточна черга запитів    ")
        current = self.head
        while current:
            print(f"[ID: {current.request_id} | {current.description}]", end=" -> ")
            current = current.next
        print("None\n ")
    

def print_matrix(matrix, message="Матриця:"):
    """
    Prints a 2D matrix to the console with formatted output.
    
    :param matrix (any):The matrix to be printed.
    :param message (str): An optional header message to display before the matrix.
    """
    
    print(f"\n{message}")
    for row in matrix:
        for x in row:
            print(f"{x:4d}", end="  ")
        print()

def sort_row_recursively(row, n):
    """
    Sorts a single row in ascending order using a Bubble Sort
    
    :param row: The list (row) to sort.
    :param n: The number of elements to consider for the current step.
    """
    if n <= 1:
        return

    for i in range(n - 1):
        if row[i] > row[i + 1]:
            row[i], row[i + 1] = row[i + 1], row[i]
    
    sort_row_recursively(row, n - 1)

def sort_rows_manual(matrix):
    """
    Iterates through the matrix and sorts each row individually
    
    :param matrix: The matrix containing rows to be sorted.
    """
    for row in matrix:
        sort_row_recursively(row, len(row))

def get_column_minimums(matrix):
    """
    Finds the minimum element in each column of the matrix (fi(aij)).
    
    :param matrix: The input matrix.
    :return: A list containing the minimum value from each column.
    """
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
    """
    Calculates the product of all values in the provided list.
    
    :param values: A list of integer values (e.g., column minimums).
    :return: The product of all elements in the list.
    """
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

    print_matrix(A, "Наша несортована матриця:")

    sort_rows_manual(A) 
    print_matrix(A, "Матриця після сортування :")

    fi_values = get_column_minimums(A)
    print("\nЗначення fi (мінімуми у стовпцях):")
    print(fi_values)

    result_F = calculate_F(fi_values)
    print(f"Результат F (добуток всіх fi): {result_F}")
    print("Sort end")
    print("")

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
