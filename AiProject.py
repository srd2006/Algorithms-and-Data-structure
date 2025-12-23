import random
from collections import deque
import heapq
from itertools import count
import matplotlib.pyplot as plt
import qrcode

# =============================
# 1. Классы билетов и пользователей
# =============================
class Ticket:
    def __init__(self, ticket_id, seat, price, zone):
        self.ticket_id = ticket_id
        self.seat = seat
        self.price = price
        self.zone = zone
        self.user = None
        self.not_booked = True
        self.failed_booking = False

    def generate_qr(self):
        if not self.user: return
        data = f"Ticket {self.ticket_id} | User: {self.user.name} | Zone: {self.zone} | Seat: {self.seat} | Price: {self.price}"
        qrcode.make(data).save(f"QR_{self.user.name}_{self.ticket_id}.png")

class User:
    def __init__(self, name, priority=0):
        self.name = name
        self.priority = priority
        self.history = []

# =============================
# 2. Очередь с приоритетом
# =============================
class BookingQueue:
    def __init__(self):
        self.queue = []
        self.counter = count()
    def add_user(self, user):
        heapq.heappush(self.queue, (-user.priority, next(self.counter), user))
    def pop_user(self):
        return heapq.heappop(self.queue)[2] if self.queue else None
    def is_empty(self):
        return len(self.queue) == 0

# =============================
# 3. Система бронирования
# =============================
class BookingSystem:
    def __init__(self):
        self.tickets = []
        self.users = []
        self.queue = BookingQueue()

    def add_ticket(self, ticket):
        self.tickets.append(ticket)

    def add_user(self, user):
        self.users.append(user)
        self.queue.add_user(user)

    def book_ticket_auto(self):
        while not self.queue.is_empty():
            user = self.queue.pop_user()
            possible_tickets = [t for t in self.tickets if t.user is None]
            if not possible_tickets:
                for t in self.tickets:
                    if t.not_booked and t.user is None:
                        t.failed_booking = True
                break
            weights = [0.2 if t.price==7000 else 0.4 for t in possible_tickets]
            ticket = random.choices(possible_tickets, weights=weights, k=1)[0]
            ticket.user = user
            ticket.not_booked = False
            user.history.append(ticket)

    def cancel_booking(self, ticket_id):
        ticket = next((t for t in self.tickets if t.ticket_id==ticket_id), None)
        if ticket and ticket.user:
            ticket.user.history.remove(ticket)
            print(f"Бронь отменена для {ticket.user.name} на билет {ticket_id}")
            ticket.user = None
            ticket.not_booked = True
            ticket.failed_booking = False

    def mark_failed_booking(self, ticket_id):
        ticket = next((t for t in self.tickets if t.ticket_id==ticket_id), None)
        if ticket and ticket.user is None:
            ticket.failed_booking = True

    def show_tickets_full_status(self):
        for t in self.tickets:
            if t.user:
                status = f"Занят {t.user.name}"
            elif t.failed_booking:
                status = "Не успели"
            else:
                status = "Свободен"
            print(f"ID:{t.ticket_id} Seat:{t.seat} Zone:{t.zone} Price:{t.price} {status}")

    # =============================
    # Визуализация
    # =============================
    def visualize(self):
        zones = list(set(t.zone for t in self.tickets))
        counts = [sum(1 for t in self.tickets if t.zone==z) for z in zones]
        booked = [sum(1 for t in self.tickets if t.zone==z and t.user) for z in zones]
        plt.figure(figsize=(8,4))
        plt.bar(zones, counts, alpha=0.5, label="Всего")
        plt.bar(zones, booked, color='red', label="Забронировано")
        plt.title("Билеты по зонам")
        plt.ylabel("Количество билетов")
        plt.legend()
        plt.show()

        prices = sorted(list(set(t.price for t in self.tickets)))
        counts_price = [sum(1 for t in self.tickets if t.price==p) for p in prices]
        booked_price = [sum(1 for t in self.tickets if t.price==p and t.user) for p in prices]
        plt.figure(figsize=(8,4))
        plt.bar([str(p)+" тг" for p in prices], counts_price, alpha=0.5, label="Всего")
        plt.bar([str(p)+" тг" for p in prices], booked_price, color='red', label="Забронировано")
        plt.title("Билеты по цене")
        plt.ylabel("Количество билетов")
        plt.legend()
        plt.show()

        people_counts = [sum(1 for t in self.tickets if t.price==p and t.user) for p in prices]
        plt.figure(figsize=(8,4))
        plt.bar([str(p)+" тг" for p in prices], people_counts, color=['gold','blue','green'])
        plt.title("Количество людей, купивших билет")
        plt.ylabel("Число людей")
        plt.show()

# =============================
# 4. Мини-примеры структур данных и алгоритмов
# =============================
def demo_structures_algorithms():
    print("\n--- Мини-примеры структур данных и алгоритмов ---\n")

    # Стек
    stack = []
    stack.append(1)
    stack.append(2)
    stack.pop()  # O(1)

    # Очередь
    queue = deque([1,2,3])
    queue.popleft()  # O(1)

    # Двусвязный список
    class Node:
        def __init__(self, val): self.val=val; self.prev=None; self.next=None
    n1 = Node(1); n2=Node(2); n1.next=n2; n2.prev=n1

    # Кольцевой список
    n2.next=n1; n1.prev=n2

    # Hash Table
    h = {}
    h['a']=1; h['b']=2

    # BST
    class BSTNode:
        def __init__(self,val): self.val=val; self.left=None; self.right=None
    root=BSTNode(10)
    root.left=BSTNode(5)
    root.right=BSTNode(15)

    # AVL пример вставки (упрощенный)
    class AVLNode:
        def __init__(self,val): self.val=val; self.left=None; self.right=None; self.height=1
    avl_root=AVLNode(10)
    avl_root.left=AVLNode(5)

    # Сортировка (Bubble Sort)
    arr=[5,3,8,1]
    for i in range(len(arr)):
        for j in range(len(arr)-1-i):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    # Линейный поиск
    x=1
    for i,v in enumerate(arr):
        if v==x: break

    # DFS на графе
    graph={0:[1,2],1:[2],2:[0,3],3:[3]}
    visited=set()
    def dfs(v):
        if v in visited: return
        visited.add(v)
        for u in graph[v]: dfs(u)
    dfs(0)

    print("Мини-примеры выполнены (структуры данных и алгоритмы)")

# =============================
# 5. Основной запуск системы
# =============================
system = BookingSystem()
ticket_id = 1
for _ in range(20): system.add_ticket(Ticket(ticket_id, f"A{ticket_id}", 15000, "VIP")); ticket_id+=1
for _ in range(35): system.add_ticket(Ticket(ticket_id, f"B{ticket_id}", 9000, "Fanzona")); ticket_id+=1
for _ in range(15): system.add_ticket(Ticket(ticket_id, f"C{ticket_id}", 7000, "Танцпол")); ticket_id+=1

first_names = ["Арлан","Жарас","Мадина","Самал","Айдар","Алиса","Нурлан","Дина","Ерлан","Сауле"]
last_names = ["Иванов","Петров","Серик","Нурмат","Кайрат","Аружан","Айсель","Тимур","Гульнар","Аслан"]
for _ in range(100):
    name = random.choice(first_names)+" "+random.choice(last_names)
    priority=random.choice([0,1])
    system.add_user(User(name, priority))

print("Состояние билетов до бронирования:")
system.show_tickets_full_status()

system.book_ticket_auto()
qr_users=random.sample([u for u in system.users if u.history],15)
for u in qr_users:
    for t in u.history: t.generate_qr()

print("\nСостояние билетов после бронирования:")
system.show_tickets_full_status()
system.visualize()

system.cancel_booking(3)
system.mark_failed_booking(10)
print("\nПосле отмены и пометки 'не успели':")
system.show_tickets_full_status()

demo_structures_algorithms()
