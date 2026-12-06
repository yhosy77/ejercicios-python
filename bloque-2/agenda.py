contactos = {
    "Ana":   {"telefono": "3001234567", "ciudad": "Chía"},
    "Pedro": {"telefono": "3109876543", "ciudad": "Bogotá"},
}

print(contactos["Ana"]["ciudad"])

contactos["Pepito"] = {"telefono": "300093478911", "ciudad": "Chía"}
print(contactos)

contactos["Pedro"]["telefono"] = "3103456789"
print(contactos)
print("")

for nombre, datos in contactos.items():
    if datos["ciudad"] == "Chía":
        print(nombre, datos)

def buscar (contactos, nombre):
    return contactos.get(nombre)

def mostrar_ciudad(contactos, nombre):
    datos_contacto = buscar(contactos, nombre)
    if datos_contacto is None:
        print("El contacto no existe")
    else: 
        print(datos_contacto["ciudad"])

mostrar_ciudad(contactos, "Ana")
mostrar_ciudad(contactos, "pancracio")