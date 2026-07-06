import funciones

def menuPrincipal():
    print("\t\t....:::: M E N U  P R I N C I P A L ::::...\n")
    opcion=input("\n\t1.- Agregar\n\t2.- Borrar\n\t3.- Modificar\n\t4.- Mostrar\n\t5.- Buscar\n\t6.- Limpiar\n\t7.- Salir\n\t\tEscribe una opción: ").strip()
    return opcion
     
def agregarPeliculas(pelis):
    print("\t\t....:::: AGREGAR CARACTERISTICAS A UNA PELICULAS ::::...\n")
    caracteristica=input("Ingresa la caracteristica: ").lower().strip()
    valor=input("Ingresa el valor de la caracteristica: ").upper().strip()
    pelis[caracteristica]=valor
    funciones.accionExitosa()
    
def mostrarPeliculas(pelis):
    print("\t\t....:::: MOSTRAR LAS CARACTERISTICAS DE LA PELICULAS ::::...\n")
    if len(pelis)>0:
            print("\t Caracteristica \t\t Valor")
            for i in pelis:
                print(f"\t{i}\t\t{pelis[i]}")
            funciones.espereTecla()
    else:
        input("... ¡No existe ninguna caracteristica en la Pelicula, verifique! ...")
   
def limpiarPeliculas(pelis):
     print("\t\t....:::: BORRRAS TODAS LAS CARACTERISTICAS DE LA PELICULAS ::::...\n") 
     if len(pelis)>0:
         opc=""
         while opc!="si" and opc!="no":
             opc=input("¿Deseas borrar TODAS las peliculas (Si/No)? ").lower().strip()
         if opc=="si":
             pelis.clear()
             funciones.accionExitosa()
     else:
         input("\n\t...¡No existen caracteristicas que borrar, verifique! ....")
    
def buscarPeliculas(pelis):
    print("\t\t....:::: BUSCAR CARACTERISTICAS DE LA PELICULA ::::...\n")   
    caracteristica=input("Escribe el nombre de la caracteristica: ").upper().strip()

    print("\tCaracteristica\t\tValor")
    noencontro=False
    for i in range(0,len(pelis)):
        if caracteristica==i:
              print(f"\t{i}\t\t{pelis[i]}")
              noencontro=True
        funciones.espereTecla()
    if not (noencontro):
        input("\n\t...¡No existe esta caracteristica que andas buscando!...")

def borrarPeliculas(pelis):
    print("\t\t....:::: BORRAR LA CARACTERISTICA DE LA PELICULA ::::...\n")   
    caracteristica=input("Escribe el nombre de la caracteristica: ").upper().strip()
    noencontro=True
    if caracteristica in pelis:
        for i in range(0,len(pelis)):
            if caracteristica==pelis[i]:
              opc=""
              while opc!="si" and opc!="no":
                opc=input("¿Deseas borrar la caracteristica (Si/No)? ").lower().strip()
              if opc=="si":
                pelis.pop(caracteristica)
                funciones.accionExitosa()
                noencontro=False
        
    if noencontro:
        input("\n\t...¡No existe la pelicula que andas buscando!...")

def modificarPeliculas(pelis):
    print("\t\t....:::: MODIFICAR LA CARACTERISTICA DE UNA PELICULA ::::...\n")   
    caracteristica=input("Escribe el nombre de la caracteristica: ").upper().strip()
    noencontro=True
    for i in pelis:
        if caracteristica==pelis[i]:
            opc=""
            while opc!="si" and opc!="no":
                opc=input("¿Deseas mofificar la caracteristica (Si/No)? ").lower().strip()
            if opc=="si":
                pelis[i]=input("Escribe el nuevo nombre: ").upper().strip()
                funciones.accionExitosa()
            noencontro=False
    if noencontro:
        input("\n\t...¡No existe la caracteristica que andas buscando!...")


def buscarPeliculas2(pelis):
    print("\t\t....:::: BUSCAR CARACTERISTICAS DE LA PELICULA ::::....\n")   
    caracteristica=input("Escribe el nombre de la caracteristica: ").lower().strip()
    noencontro=True
    for i in pelis:
        if caracteristica == i:
            print("\tCaracteristica\t\tValor")
            print(f"\t{i}\t\t{pelis[i]}")
            noencontro=False
            funciones.espereTecla()
    if noencontro:
        input("\n\t...¡No existe esta característica que andas buscando!...")
