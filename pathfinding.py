from collections import deque
import heapq


def bfs_iterative(graph, start):
    # Ініціалізація порожньої множини для зберігання відвіданих вершин
    visited = set()
    # Ініціалізація черги з початковою вершиною
    queue = deque([start])

    while queue:  # Поки черга не порожня, продовжуємо обхід
        # Вилучаємо першу вершину з черги
        vertex = queue.popleft()
        # Перевіряємо, чи була вершина відвідана раніше
        if vertex not in visited:
            # Якщо не була відвідана, друкуємо її
            print(vertex, end=" ")
            # Додаємо вершину до множини відвіданих вершин
            visited.add(vertex)
            # Додаємо всіх невідвіданих сусідів вершини до кінця черги
            # Операція різниці множин вилучає вже відвідані вершини
            queue.extend(sorted(set(graph[vertex]) - visited))
    # Повертаємо множину відвіданих вершин після завершення обходу
    return visited


def dfs_iterative(graph, start_vertex):
    visited = set()
    stack = [start_vertex]
    while stack:
        vertex = stack.pop()

        if vertex not in visited:
            print(vertex, end=" ")
            visited.add(vertex)

            # 1. Отримуємо сусідів
            all_neighbors = graph.neighbors(vertex)

            # 2. Фільтруємо невідвіданих сусідів і сортуємо у зворотньому порядку
            # Сортування: забезпечує, що, наприклад, 'A' витягнеться раніше за 'B'
            neighbors_to_add = sorted(
                [n for n in all_neighbors if n not in visited],  # Фільтр: лише невідвідані
                reverse=True  # Зворотний порядок: для LIFO
            )

            # 3. Додаємо в стек
            stack.extend(neighbors_to_add)
    
    return visited


def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph.nodes()}
    distances[start] = 0
    
    previous = {vertex: None for vertex in graph.nodes()}
    
    priority_queue = [(0, start)]
    visited = set()
    
    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        for neighbor in graph.neighbors(current_vertex):
            weight = graph[current_vertex][neighbor]['weight']
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))
    
    return distances, previous


def get_shortest_path(previous, start, end):
    path = []
    current = end
    
    if previous[current] is None and current != start:
        return None
    
    while current is not None:
        path.append(current)
        current = previous[current]
    
    path.reverse()
    return path