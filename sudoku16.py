
from collections import deque
from math import isqrt
from time import perf_counter
import csv

class Problem:
    def __init__(self, initial):
        self.size = len(initial)
        self.height = isqrt(self.size)
        self.values = set(range(1, self.size + 1))
        self.initial = tuple(tuple(row) for row in initial)
        if not self.size or self.height**2 != self.size or any(len(row) != self.size for row in initial):
            raise ValueError('El tablero debe ser cuadrado con bloques cuadrados.')
        for unit in self.units(self.initial):
            nums = [v for v in unit if v != 0]
            if any(v not in self.values for v in nums) or len(nums) != len(set(nums)):
                raise ValueError('Tablero inicial invalido.')

    def units(self, state):
        yield from state
        yield from zip(*state)
        b = self.height
        for r in range(0, self.size, b):
            for c in range(0, self.size, b):
                yield [state[i][j] for i in range(r, r+b) for j in range(c, c+b)]

    def get_spot(self, state):
        for r, row in enumerate(state):
            for c, value in enumerate(row):
                if value == 0:
                    return r, c
        return None

    def actions(self, state):
        spot = self.get_spot(state)
        if spot is None:
            return
        r, c = spot
        b = self.height
        r0, c0 = r//b*b, c//b*b
        used = set(state[r]) | {row[c] for row in state}
        used |= {state[i][j] for i in range(r0,r0+b) for j in range(c0,c0+b)}
        for value in sorted(self.values - used):
            yield value, r, c

    def result(self, state, action):
        value, r, c = action
        return state[:r] + (state[r][:c] + (value,) + state[r][c+1:],) + state[r+1:]

    def check_legal(self, state):
        return all(set(unit) == self.values for unit in self.units(state))

class Node:
    def __init__(self, state, id, parent=None, action=None, depth=0):
        self.state, self.id, self.parent = state, id, parent
        self.action, self.depth = action, depth

    def expand(self, problem):
        for action in problem.actions(self.state):
            yield problem.result(self.state, action), action


def search(problem, strategy, limit=100000):
    start = perf_counter()
    root = Node(problem.initial, 0)
    frontier = deque([root])
    records = [[0, '', 0, '', '', '', '', 'pendiente']]
    visited = 0
    peak = 1
    solution = None
    status = 'sin solucion'
    while frontier:
        node = frontier.popleft() if strategy == 'BFS' else frontier.pop()
        visited += 1
        records[node.id][6] = visited
        if problem.check_legal(node.state):
            records[node.id][7] = 'solucion'
            solution, status = node, 'solucion encontrada'
            break
        records[node.id][7] = 'hoja'
        for state, action in node.expand(problem):
            if len(records) >= limit:
                records[node.id][7] = 'limite'
                status = 'limite de nodos alcanzado (busqueda incompleta)'
                break
            child = Node(state, len(records), node.id, action, node.depth+1)
            value, r, c = action
            records.append([child.id, node.id, child.depth, r+1, c+1, value, '', 'pendiente'])
            records[node.id][7] = 'expandido'
            frontier.append(child)
            peak = max(peak, len(frontier))
        if records[node.id][7] == 'limite':
            break
    elapsed = perf_counter() - start
    with open('nodos_'+strategy+'.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['id','padre','profundidad','fila','columna','valor','orden_visita','estado'])
        writer.writerows(records)
    print(f'\n{strategy}: {status}')
    if solution:
        print_board(solution.state)
    print(f'Tiempo de busqueda: {elapsed:.6f} segundos')
    print(f'Nodos generados: {len(records)} | Visitados: {visited} | Maximo frontera: {peak}')
    print(f'Registro: nodos_{strategy}.csv')
    return solution


def BFS(problem):
    return search(problem, 'BFS')


def DFS(problem):
    return search(problem, 'DFS')


def print_board(board):
    b = isqrt(len(board))
    line = '+'.join(['-'*(3*b+1)]*b)
    for r, row in enumerate(board):
        if r and r % b == 0:
            print(line)
        print(' | '.join(' '.join(f'{v:2}' if v else ' .' for v in row[c:c+b]) for c in range(0,len(row),b)))


def example():
    # Patron valido de 16x16; se quitan 20 valores para una prueba controlada.
    board = [[(4*(r%4)+r//4+c)%16+1 for c in range(16)] for r in range(16)]
    holes = [(0,0),(0,8),(2,0),(2,8)] + [(r,(3*r+1)%16) for r in range(16)]
    for r,c in holes:
        board[r][c] = 0
    return board

if __name__ == '__main__':
    board = example()
    print('Sudoku inicial:')
    print_board(board)
    problem = Problem(board)
    BFS(problem)
    DFS(problem)
