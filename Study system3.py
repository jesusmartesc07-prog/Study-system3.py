estudiantes = []
while True:

     print("1.Mostrar estudiantes.")
     print("2.Agregar estudiante.")
     print("3.Buscar estudiante.")
     print("4.Salir")

     opc = input("selepciona una opcion: ")

     match opc:
         case "1":
              for estudiante in estudiantes:
                  print(estudiante)
              if not bool(estudiantes):
                   print("No hay productos registrados.")
         case "2":
                nombre = input("Dame el nombre: ")
                edad = int(input("Dame la edad: "))
                curso = int(input("es que curso estas: "))
                nota = int(input("dame tu nota: "))

                estudiante = {
                  "nombre": nombre,
                  "edad": edad,
                  "curso": curso,
                  "nota": nota
                }

                estudiantes.append(estudiante)

          case "3":
               buscar = input("dame el nombre del estudiante: ")

               encontrar = False

               for estudiante in estudiantes:
                   print(estudiante)
               if not bool(estudiantes):
                   print("no hay productos registrados")
         case "5":
             break




