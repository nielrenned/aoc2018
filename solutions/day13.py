LEFT     = 0
STRAIGHT = 1
RIGHT    = 2

clockwise     = lambda x, y: (-y,  x)
anticlockwise = lambda x, y: ( y, -x)

def process_raw_input(raw_input: str, _):
    carts = []
    map = {}
    for y, line in enumerate(raw_input.split('\n')):
        for x, c in enumerate(line):
            if c in '<>':
                map[(x,y)] = '-'
                if c == '<': carts.append([(x, y), (-1, 0)])
                if c == '>': carts.append([(x, y), ( 1, 0)])
            elif c in '^v':
                map[(x,y)] = '|'
                if c == '^': carts.append([(x, y), (0, -1)])
                if c == 'v': carts.append([(x, y), (0,  1)])
            else:
                map[(x,y)] = c
    return map, carts


def move_cart(cart_id, map, positions, velocities, turns):
    pos = positions[cart_id]
    vx, vy = velocities[cart_id]
    positions[cart_id] = (pos[0] + vx, pos[1] + vy)
    c = map[positions[cart_id]]

    if c == '+':
        turn = turns[cart_id]
        if turn == LEFT:       velocities[cart_id] = anticlockwise(vx, vy)
        elif turn == RIGHT:    velocities[cart_id] = clockwise(vx, vy)
        elif turn == STRAIGHT: velocities[cart_id] = (vx, vy)
        turns[cart_id] = (turn + 1) % 3
    elif c == '\\': velocities[cart_id] = (vy, vx)
    elif c == '/':  velocities[cart_id] = (-vy, -vx)
    else:           velocities[cart_id] = (vx, vy)


def solve(input):
    map, carts = input
    cart_ids = list(range(len(carts)))
    positions  = {i: pos for i, (pos, _) in enumerate(carts)}
    velocities = {i: vel for i, (_, vel) in enumerate(carts)}
    turns      = {i: LEFT for i in cart_ids}

    part1_done = False

    while len(cart_ids) > 1:
        cart_ids.sort(key=lambda i: positions[i][::-1])

        i = 0
        while i < len(cart_ids):
            cart_id = cart_ids[i]
            move_cart(cart_id, map, positions, velocities, turns)

            # Check for collisions
            new_position = positions[cart_id]
            for other_cart_id, other_position in positions.items():
                if other_cart_id == cart_id: continue
                if other_position == new_position and other_cart_id in cart_ids:
                    if not part1_done:
                        yield f'{new_position[0]},{new_position[1]}'
                        part1_done = True

                    # CAREFULLY delete the carts
                    del cart_ids[i]; i -= 1
                    j = cart_ids.index(other_cart_id)
                    del cart_ids[j]
                    if j <= i: i -= 1
            i += 1

    last_position = positions[cart_ids[0]]
    yield f'{last_position[0]},{last_position[1]}'


