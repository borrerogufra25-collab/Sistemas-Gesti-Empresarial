# 18. Crea karma_programador(commits, bugs, cafes=0) que devuelva un 'índice de karma' calculado
# como:
# karma = commits * 2 - bugs * 3 + cafes
# El karma no puede ser menor que 0; si el resultado es negativo, devuelve 0.


karma = 0


def karma_programador(commits: int, bugs: int, cafes: int = 0):
    karma = commits * 2 - bugs * 3 + cafes
    if karma < 0:
        return 0
    return karma


karma = karma_programador(10, 2, 3)
print(f'Karma: {karma}')
karma = karma_programador(1, 5)
print(f'Karma (negativo → 0): {karma}')
