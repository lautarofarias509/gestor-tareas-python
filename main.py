import json
print("bienvenido a mi gestor de tareas")
print("proyecto desarrollado en python")

class Tarea:
    def __init__(self,descripcion,completada=False):
        self.descripcion = descripcion
        self.completada = completada

class gestor_tareas:
    def __init__(self):
        self.tareas =[]
    def agregar_tareas(self,tarea):
        self.tareas.append(tarea)
        self.guardar_tareas()
    def mostrar_tareas(self):
        if not self.tareas:
            print("no hay tareas registradas")
            return
        for indice, tarea in enumerate(self.tareas, start = 1):
            if tarea.completada:
                estado = "completada"
            else:
                estado = "pendiente"
            print(indice, tarea.descripcion, estado)
    def completar_tarea(self,descripcion):
        encontrada = False
        for tarea in self.tareas:
            if tarea.descripcion == descripcion:
                tarea.completada = True
                encontrada = True
                print("tarea encontrada")
        if encontrada == True:
            self.guardar_tareas()
        else:
            print("tarea no encontrada")
            
    def eliminar_tarea(self,descripcion):
        encontrada = False
        for tarea in self.tareas:
            if tarea.descripcion == descripcion:
                encontrada = True
                self.tareas.remove(tarea)
                break
        if encontrada == True:
            print("tarea eliminada correctamente")
            self.guardar_tareas()
        else:
            print("tarea no encontrada")
            
    def guardar_tareas(self):
        datos = []
        for tarea in self.tareas:
            datos.append({
                "descripcion": tarea.descripcion,
                "completada": tarea.completada
            })
        with open("tareas.json", "w", encoding="utf-8") as archivo:
            json.dump(datos,archivo,indent=4, ensure_ascii=False)
    def cargar_tareas(self):
        try:
    
            with open("tareas.json", "r", encoding="utf-8") as archivo:
             datos = json.load(archivo)
             for tarea in datos:
                 descripcion = tarea["descripcion"]
                 completada = tarea["completada"]
                 nueva_tarea = Tarea(descripcion, completada)
                 self.tareas.append(nueva_tarea)
        except FileNotFoundError:
            print("todavia no hay tareas guardadas")

def main():
    gestor = gestor_tareas()
    gestor.cargar_tareas()

    while True:
        print("gestor de tareas")
        print("1) agregar tarea")
        print("2)mostrar tareas")
        print("3)completar tarea")
        print("4)eliminar tarea")
        print("5)salir")
    
        opcion = input("seleccione una opcion: ")


        if opcion == "1":
            descripcion = input("ingrese una descripcion: ").strip()
            if descripcion == "":
                print("la descripcion no puede estar vacia")
            else:
                nueva_tarea = Tarea(descripcion)
                gestor.agregar_tareas(nueva_tarea)
        elif opcion == "2":
            gestor.mostrar_tareas()
        elif opcion == "3":
            descripcion = input("ingrese la tarea que desea completar: ")
            gestor.completar_tarea(descripcion)
        elif opcion == "4":
            descripcion = input("ingrese la tarea que desea eliminar: ")
            gestor.eliminar_tarea(descripcion)
        elif opcion == "5":
            print("salir")
            break
        else:
            print("opcion invalida")

if __name__ == "__main__":
    main()


        


            
                 
        
            



