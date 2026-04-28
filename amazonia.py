# amazonia.py
# programa sobre animales de la amazonia
animales = [
    {"nombre":"jaguar","dato": "Es el felino mas grande de America"},

]

print("===Animales de la amazonia===")
for animal in animales:
    print(f"- {animal['nombre']}: {animal['dato']}")
