
import csv
import os
import random
from pathlib import Path
from collections import defaultdict
from datetime import datetime
from html import escape
from sudoku16 import Problem, search, example, print_board


def graficar(csv_path, salida):
    with open(csv_path, newline='', encoding='utf-8-sig') as f:
        nodes = list(csv.DictReader(f))
    if not nodes:
        raise ValueError('CSV vacio')
    byid = {int(n['id']): n for n in nodes}
    children = defaultdict(list)
    for n in nodes:
        if n['padre'] != '':
            children[int(n['padre'])].append(int(n['id']))
    # Ubicar hojas consecutivamente y padres sobre sus hijos.
    pos = {}
    leaf = 0
    for n in reversed(nodes):
        i = int(n['id'])
        if children[i]:
            x = sum(pos[c][0] for c in children[i]) / len(children[i])
        else:
            x = 85 + leaf * 155
            leaf += 1
        pos[i] = (x, 100 + int(n['profundidad']) * 100)
    width = max(650, leaf * 155 + 30)
    height = max(y for x,y in pos.values()) + 85
    colors = {'expandido':'#2563eb','solucion':'#15803d','hoja':'#b91c1c','pendiente':'#64748b','limite':'#a16207'}
    path = set()
    goal = next((n for n in nodes if n['estado']=='solucion'), None)
    while goal is not None:
        path.add(int(goal['id']))
        goal = byid[int(goal['padre'])] if goal['padre'] != '' else None
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">', '<rect width="100%" height="100%" fill="white"/>', f'<text x="20" y="28" font-size="20" font-family="Arial" font-weight="bold">{escape(Path(csv_path).stem)} | {len(nodes)} nodos</text>', '<text x="20" y="53" font-family="Arial" font-size="12">Azul: expandido | Verde: solucion | Rojo: hoja sin salida | Gris: pendiente | Ocre: limite</text>']
    for n in nodes:
        i = int(n['id']); x,y = pos[i]
        if n['padre'] != '':
            px,py = pos[int(n['padre'])]
            color = '#15803d' if i in path else '#94a3b8'
            parts.append(f'<line x1="{px}" y1="{py+24}" x2="{x}" y2="{y-24}" stroke="{color}" stroke-width="{3 if i in path else 1.4}"/>')
    for n in nodes:
        i=int(n['id']); x,y=pos[i]; color=colors.get(n['estado'],'#64748b')
        move = f"F{n['fila']} C{n['columna']} = {n['valor']}" if n['padre'] != '' else 'Raiz'
        parts.append(f'<rect x="{x-65}" y="{y-24}" width="130" height="48" rx="7" fill="{color}"/>')
        for dy, label in [(-8,f"N{i} | Visita {n['orden_visita'] or '-'}"),(9,move)]:
            parts.append(f'<text x="{x}" y="{y+dy}" text-anchor="middle" font-family="Arial" font-size="12" fill="white">{escape(label)}</text>')
    parts.append('</svg>')
    Path(salida).write_text('\n'.join(parts), encoding='utf-8')


def tablero(holes, seed):
    rng = random.Random(seed)
    symbols = list(range(1,17)); rng.shuffle(symbols)
    board = [[symbols[(4*(r%4)+r//4+c)%16] for c in range(16)] for r in range(16)]
    for i in rng.sample(range(256), holes):
        board[i//16][i%16] = 0
    return board


def ejecutar(board, name):
    p = Problem(board)
    if p.size != 16:
        raise ValueError('Se requiere un tablero de 16 x 16')
    folder = Path('resultados') / (name + '_' + datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    folder.mkdir(parents=True)
    folder = folder.resolve()
    def guardar(path, state):
        with open(path, 'w', newline='', encoding='utf-8') as f:
            csv.writer(f).writerows(state)
    guardar(folder/'sudoku_inicial.csv', board)
    print_board(board)
    old = Path.cwd()
    try:
        os.chdir(folder)
        for alg in ('BFS','DFS'):
            sol = search(p, alg, limit=100000)
            if sol:
                assert p.check_legal(sol.state)
                assert all(not v or sol.state[r][c]==v for r,row in enumerate(board) for c,v in enumerate(row))
                guardar(Path(f'solucion_{alg}.csv'), sol.state)
            graficar(f'nodos_{alg}.csv', f'arbol_{alg}.svg')
    finally:
        os.chdir(old)
    print('Resultados guardados en:', folder)


if __name__ == '__main__':
    print('1. Graficar los CSV existentes\n2. Ejemplo original (20 huecos)\n3. Ejemplo nuevo (32 huecos)\n4. Ejemplo nuevo (48 huecos)\n5. Ejemplo nuevo (64 huecos)\n6. Cargar tablero propio desde CSV\n7. Ejecutar los cuatro ejemplos')
    op = input('Elige una opcion: ').strip()
    if op == '1':
        for alg in ('BFS','DFS'):
            graficar(f'nodos_{alg}.csv', f'arbol_{alg}.svg')
        print('Arboles SVG generados en la carpeta actual.')
    elif op == '6':
        with open(input('Ruta del CSV: ').strip().strip('"'), newline='', encoding='utf-8-sig') as f:
            ejecutar([[int(v) for v in row] for row in csv.reader(f)], 'propio')
    elif op in ('2','3','4','5','7'):
        cases = {'2':(example(),'original20'),'3':(tablero(32,32),'huecos32'),'4':(tablero(48,48),'huecos48'),'5':(tablero(64,64),'huecos64')}
        for key in (cases if op=='7' else [op]):
            ejecutar(*cases[key])
    else:
        print('Opcion invalida')
