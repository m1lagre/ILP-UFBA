X, Y = map(int, input().split())

if 0 < X < 100 and 0 < Y < 100:
    if X <= 70 and Y <= 70:
        print("Coordenada valida e o navio está perto")
    if X >= 71 or Y >= 71:
        print("Coordenada valida e o navio está longe")

else:
    print("Coordenada invalida")

    X, Y = map(int, input().split())

if X < 0 or X > 100 or Y < 0 or Y > 100:
    print("Coordenada inválida")
else:
    if X <= 70 and Y <= 70:
        print("Coordenada válida e o navio está perto")
    elif X >= 71 or Y >= 71:
        print("Coordenada válida e o navio está longe")