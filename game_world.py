# world[0]: background, world[1]: object
world = [[],[],[]]

def add_object(o, depth = 2):
    world[depth].append(o)

def remove_object(o):
    for layer in world:
        if o in layer:
            layer.remove(o)
            return

        print("월드에 존재하지 않은 객체들을 삭제하려고 한다")

def update():
    for layer in world:
        for o in layer:
            o.update()

def render():
    for layer in world:
        for o in layer:
            o.draw()