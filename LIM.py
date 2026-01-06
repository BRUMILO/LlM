#Importar librerias
import os
import time
import keyboard
import threading
import random
import msvcrt
from tqdm import tqdm
from rich.console import Console

###############################################################################################
#                                       Funciones basicas                                     #
###############################################################################################

console = Console()
#Limpiar la pantalla
def clear():
    os.system('cls')    

#Opcion no valida 
def no_valido():
    clear()
    console.print('\t✘  | Opción no válida |  ✘',style='bold red')
    time.sleep(0.5)
    clear()

#Temporizador
tiempo = 0
def mensaje_tiempo_finalizado():
    console.print('\n《 ⌚  Su tiempo de respuesta ha finalizado  ⌚ 》', style='bold')
    
def temporizador(timer=0):
    global tiempo
    for x in range(timer):
        tiempo -= 1
        time.sleep(1)
    keyboard.press_and_release('enter')

#Comprobacion de opciones del menu
def iniciar_juego():
    global seleccion
    seleccion = seleccionar_operacion()
    try: 
        if not seleccion[1] == None:
            if juego == 1:
                iniciar_carrera_de_caballos()
                if terminado_caballo[0] == 1:
                    mostrar_scores_caballos_finalizado()
                    escribir_puntos(10)
                else:
                    mostrar_scores_caballos_nofinalizado()
            elif juego == 2:
                iniciar_1v1()
            else:
                inciar_completa()
                correr_scores()
    except TypeError:
        clear()

###############################################################################################
#                                         Titulos                                             #
###############################################################################################

def titulo_suma():
    with open('texto\\Completa\\SumaTitulo.txt','r',encoding='utf-8') as contenido:
        titulo = contenido.readlines()
    console.print(titulo[0], style='bold #15EAFE')
    if seleccion[1] == 1:
        console.print(titulo[2],style='bold #71FE71')
    elif seleccion[1] == 2:
        console.print(titulo[3],style='bold #71FE71')
    else:
        console.print(titulo[4],style='bold #71FE71')
    console.print(titulo[1], style='bold #15EAFE')

def titulo_resta():
    with open('texto\\Completa\\RestaTitulo.txt','r',encoding='utf-8') as contenido:
        titulo = contenido.readlines()
    console.print(titulo[0], style='bold #15EAFE')
    if seleccion[1] == 1:
        console.print(titulo[2],style='bold #71FE71')
    elif seleccion[1] == 2:
        console.print(titulo[3],style='bold #71FE71')
    else:
        console.print(titulo[4],style='bold #71FE71')
    console.print(titulo[1], style='bold #15EAFE') 

def titulo_multiplicacion():
    with open('texto\\Completa\\MultiplicacionTitulo.txt','r',encoding='utf-8') as contenido:
        titulo = contenido.readlines()
    console.print(titulo[0], style='bold #15EAFE')
    if seleccion[1] == 1:
        console.print(titulo[2],style='bold #71FE71')
    elif seleccion[1] == 2:
        console.print(titulo[3],style='bold #71FE71')
    else:
        console.print(titulo[4],style='bold #71FE71')
    console.print(titulo[1], style='bold #15EAFE') 

def titulo_division():
    with open('texto\\Completa\\DivisionTitulo.txt','r',encoding='utf-8') as contenido:
        titulo = contenido.readlines()
    console.print(titulo[0], style='bold #15EAFE')
    if seleccion[1] == 1:
        console.print(titulo[2],style='bold #71FE71')
    elif seleccion[1] == 2:
        console.print(titulo[3],style='bold #71FE71')
    else:
        console.print(titulo[4],style='bold #71FE71')
    console.print(titulo[1], style='bold #15EAFE')

def mostrar_titulos():
    if seleccion[0] == 1:
        titulo_suma()
    elif seleccion[0] == 2:
        titulo_resta()
    elif seleccion[0] == 3:
        titulo_multiplicacion()
    else:
        titulo_division()

###############################################################################################
#                                         Juegos                                              #
###############################################################################################

###############################################################################
#                                   Caballos                                  #

terminado_caballo = [0]

def mostrar_scores_caballos_finalizado():
    with open('texto\\Completa\\adornos.txt','r',encoding='utf-8') as contenido:
        input()
        adornos = contenido.readlines()
        console.print(adornos[1], style='bold #009EFF')
        console.print('\t\tJuego Finalizado ', style= 'bold #30FF65')
        console.print(f'\n     Progreso: ',style='bold', end='')
        console.print(f' ━━━━━━━━━━━ ', style='bold #30FF68', end='')
        console.print(f' 100%   >>   Completado \n', style='bold')
        console.print(adornos[12], style='bold #50D2FF')
        console.print(f'   ✚   10   >   Puntos\n', style='bold #FFE844')
        console.print(adornos[3], style='bold #009EFF')
        console.print('\n\tPresione Enter para continuar...', style= 'bold #ED69FF'); input()
        clear()

def mostrar_scores_caballos_nofinalizado():
    with open('texto\\Completa\\adornos.txt','r',encoding='utf-8') as contenido:
        adornos = contenido.readlines()
        console.print(adornos[1], style='bold #009EFF')
        console.print('\t\tJuego Finalizado \n', style= 'bold #30FF65')
        console.print(adornos[12], style='bold #50D2FF')
        console.print(f'   ✚   0   >   Puntos\n', style='bold #FFE844')
        console.print(adornos[3], style='bold #009EFF')
        console.print('\n\tPresione Enter para continuar...', style= 'bold #ED69FF'); input()
        clear()

def mover_caballo():
    global progreso
    mostrar_titulos()
    progreso = tqdm(total=10, desc="Progreso", unit="pregunta", ascii=" 🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎🐎 ", bar_format='{l_bar} {bar}|META  ',leave=False)
    return progreso

def validar_respuesta_caballo(respuesta, respuesta_usuario_caballo):
    global contador_preguntas_caballo
    try:
        if int(respuesta_usuario_caballo) == respuesta:
            console.print("\n✔   ¡ Correcto !   ✔", style= 'bold #54FF32')
            time.sleep(0.5)
            clear()
            mostrar_titulos()
            progreso.update(1)
            contador_preguntas_caballo += 1
        else:
            console.print("\n✘   |  Incorrecto, intentalo de nuevo  |   ✘",style='bold red')
            time.sleep(1)
            clear()
            mostrar_titulos()
            print(progreso)
        if contador_preguntas_caballo == 10:
            console.print("\n\n\n ✔   |  Buen trabajo, juego completado  |   ✔", style=' bold #66FF57')
            console.print("\n➜  Procesando datos...", style=' bold #66FF57')
            del terminado_caballo[0]
            terminado_caballo.append(1)
            time.sleep(3)
            clear()
    except Exception:
        if tiempo == 0:
            mensaje_tiempo_finalizado()
            del terminado_caballo[0]
            terminado_caballo.append(0)
            clear()
            print(progreso)
            console.print('\n➜  Carrera no finalizada   ✘', style='bold red')
            time.sleep(1)
            clear()
        else:
            clear()
            mostrar_titulos()
            console.print(progreso)
            console.print("\n✘   |   Valor no Válido   |   ✘", style='bold red')
            time.sleep(0.5)
            clear()
            mostrar_titulos()
            console.print(progreso)

def suma_caballo():
    if contador_preguntas_caballo != 10:
        #Facil
        if seleccion[1] == 1:
            a = random.randint(0,10)
            b = random.randint(0,10)
        #Medio
        elif seleccion[1] == 2:
            a = random.randint(10,99)
            b = random.randint(10,99)
        #Dificil
        elif seleccion[1] == 3:
            a = random.randint(100,999)
            b = random.randint(100,999)
        respuesta = a+b
        console.print('\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━',style=' bold #70FFB1')
        console.print(f"\n➜  Cuánto es {a} + {b}\n>> Respuesta: ",style='bold #44FFE8', end=''); respuesta_usuario_caballo = input('') 
        return validar_respuesta_caballo(respuesta, respuesta_usuario_caballo)

def resta_caballo():
    if contador_preguntas_caballo != 10:
        #Facil
        if seleccion[1] == 1:
            a = random.randint(0,10)
            b = random.randint(0,10)
        #Medio
        elif seleccion[1] == 2:
            a = random.randint(10,99)
            b = random.randint(10,99)
        #Dificil
        elif seleccion[1] == 3:
            a = random.randint(100,999)
            b = random.randint(100,999)
        respuesta = a-b
        console.print('\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━',style=' bold #70FFB1')
        console.print(f"\n➜  Cuánto es {a} - {b}\n>> Respuesta: ", style='bold #44FFE8', end=''); respuesta_usuario_caballo= input('')
        return validar_respuesta_caballo(respuesta, respuesta_usuario_caballo)

def multiplicacion_caballo():
    if contador_preguntas_caballo != 10:
        #Facil
        if seleccion[1] == 1:
            a = random.randint(1,9)
            b = random.randint(1,9)
        #Medio
        elif seleccion[1] == 2:
            a = random.randint(10,99)
            b = random.randint(1,9)
        #Dificil
        elif seleccion[1] == 3:
            a = random.randint(10,99)
            b = random.randint(10,99)
        respuesta = a*b
        console.print('\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━',style=' bold #70FFB1')
        console.print(f"\n➜  Cuánto es {a} x {b}\n>> Respuesta: ", style='bold #44FFE8', end=''); respuesta_usuario_caballo = input('')
        return validar_respuesta_caballo(respuesta, respuesta_usuario_caballo)

def division_caballo():
    if contador_preguntas_caballo != 10:
        #Facil
        if seleccion[1] == 1:
            a = random.randint(0,9)
            b = random.randint(1,9)
        #Medio
        elif seleccion[1] == 2:
            a = random.randint(10,99)
            b = random.randint(0,9)
        #Dificil
        elif seleccion[1] == 3:
            a = random.randint(10,99)
            b = random.randint(10,99)
        c = a*b
        respuesta = c/b
        console.print('\n\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━',style=' bold #70FFB1')
        console.print(f"\n➜  Cuánto es {c} ÷ {b}\n>> Respuesta: ", style='bold #44FFE8', end=''); respuesta_usuario_caballo = input('')
        return validar_respuesta_caballo(respuesta, respuesta_usuario_caballo)

def carrera_de_caballos():
    global tiempo, contador_preguntas_caballo, tiempo_hilo_caballo
    contador_preguntas_caballo = 0
    if seleccion[0] == 1:
        tiempo += 30
        mover_caballo()
        while tiempo > 0:
            if tiempo > 0:
                suma_caballo()
    elif seleccion[0] == 2:
        tiempo += 30
        mover_caballo()
        while tiempo > 0:
            if tiempo > 0:
                resta_caballo()
    elif seleccion[0] == 3:
        tiempo += 30
        tiempo_hilo_caballo = 10
        mover_caballo()
        while tiempo > 0:
            if tiempo > 0:
                multiplicacion_caballo()
    else:
        tiempo += 30
        mover_caballo()
        while tiempo > 0:
            if tiempo > 0:
                division_caballo()

def iniciar_carrera_de_caballos():
    if seleccion[0] == 1:
        countdown_tread_caballos = threading.Thread(target= temporizador,args=(30,))
    elif seleccion[0] == 2:
        countdown_tread_caballos = threading.Thread(target= temporizador,args=(30,))
    elif seleccion[0] == 3:
        countdown_tread_caballos = threading.Thread(target= temporizador,args=(30,))
    else:
        countdown_tread_caballos = threading.Thread(target= temporizador,args=(30,))
    countdown_tread_caballos.start()
    carrera_de_caballos()


###############################################################################
#                                   1 v 1                                     #

def generar_suma_1v1():
    if seleccion[1] == 1:
        a = random.randint(0,9)
        b = random.randint(0,9)
        c = a+b  
    elif seleccion[1] == 2:
        a = random.randint(10,99)
        b = random.randint(10,99)
        c = a+b
    else:
        a = random.randint(100,999)
        b= random.randint(100,999)
        c = a+b
    return a,b,c

def suma_1v1(jugador,pos):
    global correctas
    contador_preguntas = 0
    contador_correctas = 0
    while contador_preguntas < 10:
        a,b,c = generar_suma_1v1()
        clear()
        mostrar_titulos()
        console.print('➜  Jugador:  ',style='bold #45FF9A',end=''); console.print(f'{jugador[pos]}',style='bold')
        console.print('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━', style='bold #40B4FF')
        console.print(f'{a} + {b} = ', style='bold #FD44F7', end=''); us = input('')
        try:
            if int(us) == c:
                clear()
                contador_correctas+=1
                contador_preguntas+=1
            else:
                contador_preguntas+=1
                clear()
        except ValueError:
            clear()
            contador_preguntas+=1
            continue
    correctas.append(contador_correctas)

def generar_resta_1v1():
    if seleccion[1] == 1:
        a = random.randint(0,9)
        b = random.randint(0,9)
        c = a-b  
    elif seleccion[1] == 2:
        a = random.randint(10,99)
        b = random.randint(10,99)
        c = a-b
    else:
        a = random.randint(100,999)
        b= random.randint(100,999)
        c = a-b
    return a,b,c

def resta_1v1(jugador,pos):
    global correctas
    contador_preguntas = 0
    contador_correctas = 0
    while contador_preguntas < 10:
        a,b,c = generar_resta_1v1()
        clear()
        mostrar_titulos()
        console.print('➜  Jugador:  ',style='bold #45FF9A',end=''); console.print(f'{jugador[pos]}', style='bold')
        console.print('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━', style='bold #40B4FF')
        console.print(f'{a} - {b} = ', style='bold #FD44F7', end=''); us = input('')
        try:
            if int(us) == c:
                clear()
                contador_correctas+=1
                contador_preguntas+=1

            else:
                contador_preguntas+=1
                clear()
        except ValueError:
            clear()
            contador_preguntas+=1
            continue
    correctas.append(contador_correctas)

def generar_multiplicacion_1v1():
    if seleccion[1] == 1:
        a = random.randint(0,9)
        b = random.randint(0,9)
        c = a*b  
    elif seleccion[1] == 2:
        a = random.randint(10,99)
        b = random.randint(0,9)
        c = a*b
    else:
        a = random.randint(10,99)
        b= random.randint(10,99)
        c = a*b
    return a,b,c

def multiplicacion_1v1(jugador,pos):
    global correctas
    contador_preguntas = 0
    contador_correctas = 0
    while contador_preguntas < 10:
        a,b,c = generar_multiplicacion_1v1()
        clear()
        mostrar_titulos()
        console.print('➜  Jugador:  ',style='bold #45FF9A',end=''); console.print(f'{jugador[pos]}', style='bold')
        console.print('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━', style='bold #40B4FF')
        console.print(f'{a} x {b} = ', style='bold #FD44F7', end=''); us = input('')
        try:
            if int(us) == c:
                clear()
                contador_correctas+=1
                contador_preguntas+=1
            else:
                contador_preguntas+=1
                clear()
        except ValueError:
            clear()
            contador_preguntas+=1
            continue
    correctas.append(contador_correctas)

def generar_division_1v1():
    if seleccion[1] == 1:
        a = random.randint(0,9)
        b = random.randint(1,9)
        c = a*b
        d = c/b  
    elif seleccion[1] == 2:
        a = random.randint(10,99)
        b = random.randint(1,9)
        c = a*b
        d = c/b
    else:
        a = random.randint(10,99)
        b= random.randint(10,99)
        c = a*b
        d = c/b
    return b,c,d

def division_1v1(jugador,pos):
    global correctas
    contador_preguntas = 0
    contador_correctas = 0
    while contador_preguntas < 10:
        b,c,d = generar_division_1v1()
        clear()
        mostrar_titulos()
        console.print('➜  Jugador:  ',style='bold #45FF9A',end=''); console.print(f'{jugador[pos]}', style='bold')
        console.print('\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━', style='bold #40B4FF')
        console.print(f'{c} ÷ {b} = ', style='bold #FD44F7', end=''); us = input('')
        try:
            if int(us) == d:
                clear()
                contador_correctas+=1
                contador_preguntas+=1
            else:
                contador_preguntas+=1
                clear()
        except ValueError:
            clear()
            contador_preguntas+=1
            continue
    correctas.append(contador_correctas)

def operaciones_1v1(jugador,pos):
    if seleccion[0] == 1:
        suma_1v1(jugador,pos)
    elif seleccion[0] == 2:
        resta_1v1(jugador,pos)
    elif seleccion[0] == 3:
        multiplicacion_1v1(jugador,pos)
    else:
        division_1v1(jugador,pos)

def iniciar_juego_1v1(jugador,pos):
    tiempo1 = time.time()
    operaciones_1v1(jugador,pos)
    tiempo2 = time.time()
    tiempo_final = tiempo2 - tiempo1
    tiempos.append(tiempo_final)

def ganador_1v1(jugador,pos): 
    with open('texto\\Completa\\adornos.txt','r',encoding='utf-8') as contenido:
        adornos = contenido.readlines()
    console.print(f'{adornos[1]}',style='bold #009EFF')
    if correctas[0] == 0 and correctas[1] == 0:
        console.print(f'{adornos[10]}\n',style='bold #FFA84B')
    else:
        console.print(f'\n{adornos[11]}',style='bold #50D2FF')
        if correctas[0] == correctas[1]:
            if tiempos[0] < tiempos[1]:
                console.print('  ➜   Gana el Jugador: ', style='bold #4BFF4E', end='')
                console.print(f'{jugador[0]}', style='bold')
            else:
                console.print('  ➜   Gana el Jugador: ', style='bold #4BFF4E', end='')
                console.print(f'{jugador[1]}', style='bold')
        elif correctas[0] > correctas[1]:
            console.print('  ➜   Gana el Jugador: ', style='bold #4BFF4E', end='')
            console.print(f'{jugador[0]}', style='bold')
        elif correctas[0] < correctas[1]:
            console.print('  ➜   Gana el Jugador: ', style='bold #4BFF4E', end='')
            console.print(f'{jugador[1]}', style='bold')
        console.print(f'\n{adornos[11]}',style='bold #50D2FF')
        console.print("\t\t    ►  RESULTADOS  ◄", style='bold #D744FF')
        console.print(f'\n   ➢  {jugador[0]}: \n', style='bold')
        console.print(f'        ↪  Respuestas correctas >> {correctas[0]}\n', style='bold #36FF6D')
        console.print(f'        ↪  Tiempo >>  {round(tiempos[0],2)}', style='bold #FFC236', end='')
        console.print(' segundos\n', style='bold #FFC236')
        console.print('  ====================================================', style='bold #50D2FF')
        console.print(f'\n   ➢  {jugador[1]}: \n',style='bold')
        console.print(f'        ↪  Respuestas correctas >> {correctas[1]}\n', style='bold #36FF6D')
        console.print(f'        ↪  Tiempo >>  {round(tiempos[1],2)}', style='bold #FFC236', end='')
        console.print(' segundos', style='bold #FFC236')
        console.print(f'\n{adornos[11]}\n',style='bold #50D2FF')
    console.print(f'{adornos[3]}',style='bold #009EFF')
    console.print('\n\tPresione Enter para continuar...', style='bold #ED69FF')
    input()
    clear()

def calcular_puntos_1v1(jugador):
    if not correctas[0] == 0 and correctas[1] == 0:
        if correctas[0] == correctas[1]:
            if tiempos[0] < tiempos[1]:
                asignar_puntos_1v1(jugador[0], correctas[0])
                asignar_puntos_1v1(jugador[1], -5)
            else:
                asignar_puntos_1v1(jugador[1], correctas[1])
                asignar_puntos_1v1(jugador[0], -5)
        elif correctas[0] > correctas[1]:
            asignar_puntos_1v1(jugador[0], correctas[0])
            asignar_puntos_1v1(jugador[1], -5)
        elif correctas[0] < correctas[1]:
            asignar_puntos_1v1(jugador[1], correctas[1])
            asignar_puntos_1v1(jugador[0], -5)
    else:
        pass


def correr_score_1v1(jugadores,pos):
    ganador_1v1(jugadores,pos)
    calcular_puntos_1v1(jugadores)

def ingresar_jugadores_1v1():
    jugadores = usuarios()
    keys = claves()
    jugadores_1v1 = ['','']
    console.print('\t▒  Ingresar participantes  ▒ \n', style='bold #5CFF4B')
    del jugadores_1v1[0]
    jugadores_1v1.insert(0,usuario_logueado)
    while True:
        console.print(' ➜  Ingrese el nick del segundo Jugador: ', style='bold #4BCEFF', end=''); player = input()
        if not player == usuario_logueado:
            if comprobar_usuarios(player) == True:
                del jugadores_1v1[1]
                jugadores_1v1.insert(1,player)
                while True:
                    console.print('\n ➜  Ingrese la clave del segundo Jugador: ', style='bold #4BCEFF', end='') ; clave = input()
                    pos_clave = jugadores.index(player)
                    if clave == keys[pos_clave]:
                        break
                    else:
                        clear()
                        console.print('\t✘ | Clave incorrecta | ✘  -> Ingresela de nuevo', style='bold red')
                        time.sleep(1)
                        clear()
                        console.print('\t▒  Ingresar participantes  ▒ \n', style='bold #5CFF4B')
                        console.print(' ➜  Ingrese el nick del segundo Jugador: ', style='bold #4BCEFF', end='')
                        console.print(f'{player}')
                break
            else:
                clear()
                console.print('\t✘ | Usuario no Encontrado | ✘  ➜  Ingrese uno que se encuentre registrado ', style='bold red')
                time.sleep(2.5)
                clear()
                console.print('\t▒  Ingresar participantes  ▒ \n', style='bold #5CFF4B')
        else:
            clear()
            console.print('\t✘ | No puedes ingresar tu propio usuario | ✘  ➜  Ingrese otro', style='bold red')
            time.sleep(2.5)
            clear()
            console.print('\t▒  Ingresar participantes  ▒ \n', style='bold #5CFF4B')
    clear()
    mostrar_titulos()
    console.print(f'✔  | Jugadores válidos |  ✔  ', style='bold #66FF57')
    console.print(f'\n➜  Bienvenidos: ',style='bold #66FF57',end='')
    console.print(f'{jugadores_1v1[0]} - {jugadores_1v1[1]}\n',style='bold')   
    console.print('Presione enter para continuar...', style='bold #40FFD1'); input()
    return jugadores_1v1

def iniciar_1v1():
    global correctas, tiempos
    jugadores_disponibles = usuarios()
    if not len(jugadores_disponibles) == 1:
        correctas = []
        tiempos = []
        jugadores = ingresar_jugadores_1v1()
        jugador = 1
        pos = 0
        for i in range(2):
            clear()
            mostrar_titulos()
            console.print(f" ➜   Inicia el Jugador:  ", style='bold #45FF9A',end=''); console.print(f'{jugadores[pos]}', style='bold')
            for i in range(3):
                console.print(f'\n▒  Inicia en: {3-i} segundos  ▒ ',style='bold #4578FF')
                time.sleep(2)
                clear()
                mostrar_titulos()
                console.print(f" ➜   Juega:  ", style='bold #45FF9A',end=''); console.print(f'{jugadores[pos]}', style='bold')
            clear()
            mostrar_titulos()
            iniciar_juego_1v1(jugadores,pos)
            jugador+=1
            pos += 1
            if jugador == 2:
                mostrar_titulos()
                console.print('Presione enter para continuar...', style='bold #40FFD1'); continuar = input('')
                while continuar != "":
                    no_valido()
                    mostrar_titulos()
                    console.print('Presione enter para continuar...', style='bold #40FFD1'); continuar = input('')
            else:
                correr_score_1v1(jugadores,pos)
    else:
        clear()
        console.print('\t✘ | No existe suficientes jugadores registrados | ✘  ➜  Registre uno más en el menú de registro', style='bold red')
        time.sleep(5)
        clear()


###############################################################################
#                            Juego Completa                                   #

#Validar respuestas
def validar(respuesta):
    try: 
        int(respuesta)
        usuario_completa.append(respuesta)
    except Exception:
       if tiempo > 0:
        console.print('\n✘   | Caracter no Válido |   ✘', style='bold red')
        usuario_completa.append('-')
        time.sleep(1)

#Imprimir en pantalla completar
def completar(a,b,c):
    with open('texto\\Completa\\adornos.txt', 'r', encoding='utf-8') as contenido:
        adornos = contenido.readlines()
    console.print(f'{adornos[9]}\n',style='bold #5BD2FF')
    operadores = ['+','-','x','÷']
    styles = ['bold #00FF00','bold #FFFF00','bold #FF6347']
    console.print(f'     {adornos[4]}',style='bold')
    console.print(f'{adornos[0]}', style= styles[seleccion[1]-1],end='')
    console.print(f'{a} {operadores[seleccion[0]-1]} {b} = {c}', style= 'bold #FD44F7')
    console.print(f'{adornos[0]}', style= styles[seleccion[1]-1])
    console.print(f'{adornos[9]}',style='bold #5BD2FF')

#Suma
def randomizer_suma():
    correcto = []
    #Facil 
    if seleccion[1] == 1:
        a = random.randint(0,99)
        b = random.randint(0,99)
    #Medio
    elif seleccion[1] == 2:
        a = random.randint(100,999)
        b = random.randint(100,999)
    #Dificil
    elif seleccion[1] == 3:
        a = random.randint(1000,9999)
        b = random.randint(1000,9999)
    datos = [a,b,a+b]
    datos_incompletos = [a,b,a+b]
    eliminar = random.randint(0,2)
    del datos_incompletos[eliminar]
    datos_incompletos.insert(eliminar,'__')
    correcto.append(datos[eliminar])
    completar(datos_incompletos[0],datos_incompletos[1],datos_incompletos[2])
    correcto_completa.append(correcto)

#Resta  
def randomizer_resta():
    correcto = []
    #Facil 
    if seleccion[1] == 1:
        a = random.randint(0,99)
        b = random.randint(0,99)
    #Medio
    elif seleccion[1] == 2:
        a = random.randint(100,999)
        b = random.randint(100,999)
    #Dificil
    elif seleccion[1] == 3:
        a = random.randint(1000,9999)
        b = random.randint(1000,9999)
    datos = [a,b,a-b]
    datos_incompletos = [a,b,a-b]
    eliminar = random.randint(0,2)
    del datos_incompletos[eliminar]
    datos_incompletos.insert(eliminar,'__')
    correcto.append(datos[eliminar])
    completar(datos_incompletos[0],datos_incompletos[1],datos_incompletos[2])
    correcto_completa.append(correcto)

#Multiplicación
def randomizer_multiplicacion():
    correcto = []
    #Facil 
    if seleccion[1] == 1:
        a = random.randint(1,10)
        b = random.randint(1,10)
    #Medio
    elif seleccion[1] == 2:
        a = random.randint(1,99)
        b = random.randint(1,9)
    #Dificil
    elif seleccion[1] == 3:
        a = random.randint(1,99)
        b = random.randint(1,99)
    datos = [ a, b, a*b ]
    datos_incompletos = [ a, b, a*b ]
    eliminar = random.randint(0,2)
    del datos_incompletos[eliminar]
    datos_incompletos.insert(eliminar,'__')
    correcto.append(datos[eliminar])
    completar(datos_incompletos[0],datos_incompletos[1],datos_incompletos[2])
    correcto_completa.append(correcto)

#División
def randomizer_division():
    correcto = []
    #Facil 
    if seleccion[1] == 1:
        a = random.randint(1,10)
        b = random.randint(1,10)
    #Medio
    elif seleccion[1] == 2:
        a = random.randint(0,99)
        b = random.randint(0,9)
    #Dificil
    elif seleccion[1] == 3:
        a = random.randint(0,99)
        b = random.randint(0,99)
    c = a*b
    datos = [ c, b, c/b ]
    datos_incompletos = [ c, b, c/b ]
    eliminar = random.randint(0,2)
    del datos_incompletos[eliminar]
    datos_incompletos.insert(eliminar,'__')
    correcto.append(datos[eliminar])
    completar(datos_incompletos[0],datos_incompletos[1],datos_incompletos[2])
    correcto_completa.append(correcto)

#Juego Completa 
def completa():
    global tiempo, correcto_completa, usuario_completa, tiempo_hilo_completa
    correcto_completa = []
    usuario_completa = []
    console = Console()
    if seleccion[0] == 1:
        tiempo += 25
        while tiempo > 0:
            titulo_suma()
            randomizer_suma()
            console.print('\n ▻  Ingrese su respuesta: ', style='bold #9BFFC1',end=''); respuesta = input('')
            validar(respuesta)
            clear()
    elif seleccion[0] == 2: 
        tiempo += 25
        while tiempo > 0:
            titulo_resta()
            randomizer_resta()
            console.print('\n ▻  Ingrese su respuesta: ', style='bold #9BFFC1',end=''); respuesta = input('')
            validar(respuesta)
            clear()
    elif seleccion[0] == 3:
        tiempo += 25
        while tiempo > 0:
            titulo_multiplicacion()
            randomizer_multiplicacion()
            console.print('\n ▻  Ingrese su respuesta: ', style='bold #9BFFC1',end=''); respuesta = input('')
            validar(respuesta)
            clear()
    else:
        tiempo += 25
        while tiempo > 0:
            titulo_division()
            randomizer_division()
            console.print('\n ▻  Ingrese su respuesta: ', style='bold #9BFFC1',end=''); respuesta = input('')
            validar(respuesta)
            clear()

#Scores
def contar_preguntas():
    global preguntas_completa, preguntas_correctas_completa, preguntas_incorrectas_completa, correcto_completa, usuario_completa
    preguntas_completa = 0
    preguntas_correctas_completa = 0
    preguntas_incorrectas_completa = 0
    preguntas_completa += len(usuario_completa)
    for i in range(len(correcto_completa)):
        try:
            usuario = int(usuario_completa[i])
            if correcto_completa[i][0] == usuario:
                preguntas_correctas_completa += 1
            else:
                if preguntas_completa != 0:
                    preguntas_incorrectas_completa += 1
        except Exception:
            usuario = ''
            if preguntas_completa != 0:
                if usuario == '':
                    preguntas_incorrectas_completa += 1
    if preguntas_correctas_completa + preguntas_incorrectas_completa > preguntas_completa:
        preguntas_incorrectas_completa -= 1
 
def contar_puntos():
    global puntos_completa
    puntos_completa = 0
    if preguntas_correctas_completa == 0:
        puntos_completa += 0
    elif preguntas_correctas_completa in range(1,4):
        puntos_completa += 5
    elif preguntas_correctas_completa in range(4,7):
        puntos_completa += 10
    elif preguntas_correctas_completa in range(7,10):
        puntos_completa += 15
    else:
        puntos_completa += 20
    escribir_puntos(puntos_completa)

def limpiar_base():
    global preguntas_completa, preguntas_correctas_completa, preguntas_incorrectas_completa, correcto_completa, usuario_completa, puntos_completa
    correcto_completa.clear()
    usuario_completa.clear()
    preguntas_completa *= 0
    preguntas_correctas_completa *= 0
    preguntas_incorrectas_completa *= 0
    puntos_completa *= 0

def mostrar_scores_completa():
    with open('texto\\Completa\\adornos.txt','r',encoding='utf-8') as contenido:
        adornos = contenido.readlines()
    console.print('\n\tPulsa Enter para ver tu puntaje...', style='bold #ED69FF')
    input()
    clear()
    console.print(f'{adornos[1]}', style= 'bold #67FFCF')
    if seleccion[0] == 1:
        console.print(f'{adornos[seleccion[0]+4]}', style='bold #67FFCF')
    elif seleccion[0] == 2:
        console.print(f'{adornos[seleccion[0]+4]}', style='bold #67FFCF')
    elif seleccion[0] == 3:
        console.print(f'{adornos[seleccion[0]+4]}', style='bold #67FFCF')
    else:
        console.print(f'{adornos[seleccion[0]+4]}', style='bold #67FFCF')
    console.print(f'\n▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ \n',style='bold #009EFF ')
    console.print(f'▻  Preguntas: {preguntas_completa}\n', style='bold #77FEF4')
    console.print(f'  ↪  Correctas:   {preguntas_correctas_completa}', style='bold #83FFA4')
    console.print(f'\n  ↪  Incorrectas: {preguntas_incorrectas_completa}', style='bold #FFCA79')
    console.print(f'\n▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ \n',style='bold #009EFF ')
    console.print(f'✚  Puntos:  {puntos_completa}', style='bold #69FF6B')
    console.print(f'\n▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ ▬ \n',style='bold #009EFF ')
    console.print(f'{adornos[3]}', style= 'bold #67FFCF')
    console.print('\n\tPresione Enter para continuar...', style= 'bold #ED69FF')
    input()
    clear()

def correr_scores():
    contar_preguntas()
    contar_puntos()
    mostrar_scores_completa()
    limpiar_base()

#Iniciar juego
def inciar_completa():
    if seleccion[0] == 1:
        countdown_tread_completa = threading.Thread(target= temporizador,args=(25,))
    elif seleccion[0] == 2:
        countdown_tread_completa = threading.Thread(target= temporizador,args=(25,))
    elif seleccion[0] == 3:
        countdown_tread_completa = threading.Thread(target= temporizador,args=(25,))
    else:
        countdown_tread_completa = threading.Thread(target= temporizador,args=(25,))

    countdown_tread_completa.start()
    completa()
    mensaje_tiempo_finalizado()
    time.sleep(2.5)
    clear()

###############################################################################################
#                                          Menus                                              #
###############################################################################################

###############################################################################
#Dificultad

#Opciones de dificultad
def opciones_dificultad():
    with open('texto\\dificultad.txt','r',encoding='utf-8') as contenido:
        opciones = contenido.readlines()
    styles = ['bold #00BFFF','bold #00FFFF ','bold #00BFFF','bold #00FF00','bold #FFFF00','bold #FF6347','bold red','bold #00BFFF']
    for i in range(3):
        console.print(opciones[i],style= styles[i],end='')
        if i == 2:
            print('')
    for i in range(3,8):
        console.print(opciones[i],style=styles[i])
        
#Menu de dificultad
def seleccionar_dificultad():
    clear()
    while True:
        opciones_dificultad()
        console.print('\n▸▸▸ Ingrese su selección: ', style='bold #00FF68',end=''); opcion = input('').strip()    
        while not opcion.isdigit() or int(opcion) not in range(1,5):
            no_valido()
            opciones_dificultad()
            console.print('\n▸▸▸ Ingrese su selección: ', style='bold #00FF68',end=''); opcion = input('').strip()   
        opcion = int(opcion)
        if opcion == 1:
            clear()
            return 1
        elif opcion == 2:
            clear()
            return 2
        elif opcion == 3:
            clear()
            return 3
        else:
            clear()
            break

###############################################################################
#Seleccionar operacion matematica

#Mostrar opciones
def opciones_matematicas():
    with open('texto\\operaciones_matematicas.txt','r',encoding='utf-8') as contenido:
        opciones = contenido.readlines()
    styles = ['bold #00BFFF','bold #00FFFF','bold #00BFFF','bold #00FF00','bold #FF6347','bold #00BFFF','bold #FFFF00','bold red','bold #00BFFF']
    for i in range(3):
        console.print(opciones[i],style=styles[i],end='')
        if i == 2:
            print('')
    for i in range(3,9):
        console.print(opciones[i],style=styles[i])
#Menu de opciones
def seleccionar_operacion():
    clear()
    while True:
        opciones_matematicas()
        console.print('\n▸▸▸ Ingrese su selección: ', style='bold #00FF68',end=''); opcion = input('').strip()    
        while not opcion.isdigit() or int(opcion) not in range(1,6):
            no_valido()
            opciones_matematicas()
            console.print('\n▸▸▸ Ingrese su selección: ', style='bold #00FF68',end=''); opcion = input('').strip()
        opcion = int(opcion)
        if opcion == 1:
            return 1, seleccionar_dificultad()
        elif opcion == 2:
            return 2, seleccionar_dificultad()
        elif opcion == 3:
            return 3, seleccionar_dificultad()
        elif opcion == 4:
            return 4, seleccionar_dificultad()
        else:
            clear()
            break

###############################################################################
#Menú principal 

#Opciones del menú 
def mostrar_opciones():
    with open('texto\\menu.txt','r', encoding='utf-8') as contenido:
        opciones = contenido.readlines()
    styles = ['','bold #4C82FF','bold #AE57FF','bold #4C82FF','bold #F3A900','bold #07F300','bold #D200F3','bold #4C82FF','bold #43FF6B','bold #4C82FF','bold #00FFB2','bold #B34CFF','bold #4C82FF','bold red','bold #4C82FF']
    for i in range(4):
        console.print(f'{opciones[i]}',style= styles[i],end='')
        if i == 3:
            print('')
    for i in range(4,7):
        console.print(f'{opciones[i]}',style= styles[i])
        time.sleep(0.15)
    for i in range(7,10):
        console.print(f'{opciones[i]}',style= styles[i],end='')
        if i == 9:
            print('')
    for i in range(10,15):
        console.print(f'{opciones[i]}',style= styles[i])
        if i != 13:
            time.sleep(0.15)
    console.print('\n➜  Jugador: ', style='bold #00F7FF',end=''), console.print(f'{usuario_logueado}',style='bold')
    
#Menú 
def Leyenda_de_las_matematicas():
    global juego
    while True:
        mostrar_opciones()
        console.print('\n▸▸▸ Ingrese su selección: ',style='bold #00FF68',end=''); juego = input('').strip()    
        while not juego.isdigit() or int(juego) not in range(1,7):
            no_valido()
            mostrar_opciones()
            console.print('\n▸▸▸ Ingrese su selección: ',style='bold #00FF68',end=''); juego = input('').strip()
        juego = int(juego)
        if juego == 1:
            iniciar_juego()
        elif juego == 2:
            iniciar_juego()
        elif juego == 3:
            iniciar_juego()
        elif juego == 4:
            clear()
            asignar_puntos_usuario()
            calcular_rango()
            clear()
        elif juego == 5:
            mostrar_ayuda()
        else:
            asignar_puntos_usuario()
            clear()
            break 
    
###############################################################################

###############################################################################################
#                                   Puntos del Usuario                                        #
###############################################################################################

usuario_logueado = ''

#Leer base de datos de usuarios
def usuarios():
    lista_usuarios = []
    with open('Datos_juego\\Usuarios.txt','r') as contenido:
        for i in contenido.readlines():
            lista_usuarios.append(i.strip())
    return lista_usuarios

#Leer base de datos de claves
def claves():
    lista_claves = []
    with open('Datos_juego\\Claves.txt','r') as contenido:
        for i in contenido.readlines():
            lista_claves.append(i.strip())
    return lista_claves    

#Leer base de datos de puntos
def puntos():
    lista_puntos_usuario = []
    with open('Datos_juego\\Puntos_usuario.txt','r') as contenido:
        for i in contenido.readlines():
            lista_puntos_usuario.append(int(i.strip()))
    return lista_puntos_usuario

###############################################################################

#Guardar los puntos ganados del usuario
def escribir_puntos(puntos):
    with open('Datos_juego\\Puntos_partida.txt','a',encoding='utf=8') as contenido:
        contenido.write(f'{puntos}\n')

#Sumar puntos durante el tiempo de juego
def sumar_puntos():
    with open('Datos_juego\\Puntos_partida.txt','r') as contenido:
        puntos = contenido.readlines()
        sumados = 0
        for i in range(len(puntos)):
                sumados += int(puntos[i])
        return sumados

#Eliminar los puntos de la partida 
def eliminar_puntos_partida():
    with open('Datos_Juego\\Puntos_partida.txt','w') as contenido:
        pass

#Actualizar puntos en la base de datos
def subir_puntos(pos_usuario, puntos):
    with open('Datos_juego\\Puntos_usuario.txt','r') as contenido:
        lista = contenido.readlines()
        archivo = []
        for i in range(len(lista)):
            archivo.append(int(lista[i]))
        archivo[pos_usuario] = archivo[pos_usuario] + puntos
    with open('Datos_juego\\Puntos_usuario.txt','w') as contenido:
        for i in range(len(lista)):
            contenido.write(str(archivo[i]) + '\n')

#Buscar el usuario logueado
def asignar_puntos_usuario():
    base_usuarios = usuarios()
    asiganar_puntos = sumar_puntos()
    buscar_usuario = usuario_logueado
    pos_usuario = base_usuarios.index(buscar_usuario)
    subir_puntos(pos_usuario, asiganar_puntos)
    eliminar_puntos_partida()

###############################################################################
#Asiganación de puntos en 1v1
def asignar_puntos_1v1(jugador, puntos):
    jugadores = usuarios()
    posicion_puntos = jugadores.index(jugador)
    subir_puntos(posicion_puntos,puntos)

###############################################################################################
#                                         Rangos                                              #
###############################################################################################

def mostrar_rango(rango, puntos):
    with open('texto\\Completa\\adornos.txt','r',encoding='utf-8') as contenido:
        adornos = contenido.readlines()
    console.print(f'{adornos[1]}',style='bold #20FFC9')
    console.print(f'{adornos[13]}',style='bold #FFC500')
    console.print(f'{adornos[11]}',style='bold #20FFC9')
    console.print(f'   🎲  Jugador:   ', style='bold #00FF78', end='')
    console.print(f'{usuario_logueado}\n', style='bold')
    console.print(f'{adornos[12]}',style='bold #4EFFD4')
    if rango == 0:
        console.print('   ➜  Tu rango es:  ', style='bold #EF30FF', end='')
        console.print('Aprendiz  📘', style='bold')
    elif rango == 1:
        console.print('   ➜  Tu rango es:  ', style='bold #EF30FF', end='')
        console.print('Principiante  🌱', style='bold #00FF49')
    elif rango == 2:
        console.print('   ➜  Tu rango es:  ', style='bold #EF30FF', end='')
        console.print('Experimentado  🌟', style='bold #FFE000')
    else:
        console.print('   ➜  Tu rango es:  ', style='bold #EF30FF', end='')
        console.print('Leyenda de las Matemáticas  🏆', style='bold #7000FF')
    console.print('\n   ➜  Puntos acumulados:  ', style='bold #00FF97', end='')
    console.print(f'{puntos}\n', style='bold')
    console.print(f'{adornos[11]}',style='bold #20FFC9')
    console.print(f'{adornos[3]}',style='bold #20FFC9')
    console.print('\n\t   Presione Enter para continuar...', style= 'bold #ED69FF')
    input()

def calcular_rango():
    jugadores = usuarios()
    puntos_jugadores = puntos()
    pos_jugador= jugadores.index(usuario_logueado)
    puntos_jugador = puntos_jugadores[pos_jugador]
    if puntos_jugadores[pos_jugador] <= 0:
        mostrar_rango(0, puntos_jugador)
    elif puntos_jugadores[pos_jugador] in range(0,100):
        mostrar_rango(1, puntos_jugador)
    elif puntos_jugadores[pos_jugador] in range(100, 300):
        mostrar_rango(2, puntos_jugador)
    else:
        mostrar_rango(3, puntos_jugador)

###############################################################################################
#                                           Ayuda                                             #
###############################################################################################

def mostrar_ayuda():
    with open('texto\\ayuda.txt','r',encoding='utf-8') as contenido:
        texto = contenido.readlines()
    clear()
    console.print(f'{texto[24]}',style='bold #4EFFD4')
    console.print(f'{texto[0]}',style='bold #F3A900')
    for i in range(1,5):
        console.print(f'  {texto[i]}', style='bold', end='')
        time.sleep(0.15)
    console.print(f'\n{texto[24]}',style='bold #4EFFD4')
    console.print(f'{texto[6]}',style='bold #07F300')
    for i in range(7,17):
        console.print(f'  {texto[i]}', style='bold', end='')
        time.sleep(0.15)
    console.print(f'\n{texto[24]}',style='bold #4EFFD4')
    console.print(f'{texto[17]}',style='bold #D200F3')
    for i in range(18,22):
        console.print(f'  {texto[i]}', style='bold', end='')
        time.sleep(0.15)
    console.print(f'\n{texto[24]}',style='bold #4EFFD4')
    console.print('\n\n\t    Presione Enter para continuar...', style= 'bold #ED69FF')
    input()
    clear()

###############################################################################################
#                                  Manejo de datos usuarios                                   #
###############################################################################################

#Actualizar base de datos
def actualizar_base_de_datos(usuarios_existentes,puntos_existentes,claves_existentes):
    with open('Datos_juego\\Usuarios.txt','w') as contenido:
        for i in range(len(usuarios_existentes)):
            contenido.write(str(usuarios_existentes[i]) + '\n')
    with open('Datos_juego\\Puntos_usuario.txt','w') as contenido:
        for i in range(len(usuarios_existentes)):
            contenido.write(str(puntos_existentes[i]) + '\n')
    with open('Datos_juego\\Claves.txt','w') as contenido:
        for i in range(len(usuarios_existentes)):
            contenido.write(str(claves_existentes[i]) + '\n')

#Comprobar usuarios existentes 
def comprobar_usuarios(usuario):
    usuarios_existentes = usuarios()
    for i in range(len(usuarios_existentes)):
        if usuarios_existentes[i] == usuario:
            return True
        else:
            continue

#Registro de nuevos usuarios
def register():
    usuarios_existentes = usuarios()
    claves_existentes = claves()
    puntos_existentes = puntos()
    while True:
        mostrar_register()
        console.print('\n➾  Ingrese su Nick: ',style='bold #FF7800',end=''); registrar_nuevo_usuario = input('')
        if comprobar_usuarios(registrar_nuevo_usuario) == True:
            clear()
            console.print('\t✘ | Usuario ya existente | ✘  -> Ingrese otro Nick ', style='bold red')
            time.sleep(1)
            clear()
        else:
            break
    while True:
        console.print('\n➾  Ingrese su Clave: ',style='bold #86FF5C',end=''); clave = input('')
        console.print('\n➾  Ingrese de nuevo su Clave: ',style='bold #86FF5C',end=''); confirmar_clave = input('')
        if clave == confirmar_clave:
            break
        else:
            clear()
            console.print('\t✘ | No coincide su clave | ✘  -> Ingresela de nuevo', style='bold red')
            time.sleep(1)
            clear() 
            mostrar_register()
            console.print('\n➾  Ingrese su Nick: ',style='bold #FF7800',end='')
            console.print(f'{registrar_nuevo_usuario}')
    usuarios_existentes.append(registrar_nuevo_usuario)
    puntos_existentes.append('0')
    claves_existentes.append(clave)
    actualizar_base_de_datos(usuarios_existentes,puntos_existentes,claves_existentes)
    clear()
    console.print(f'✔  | Usuario registrado con exito |  ✔  ', style='bold #66FF57')
    console.print(f'\n➜  Bienvenido: ',style='bold #66FF57',end='')
    console.print(f'{registrar_nuevo_usuario}',style='bold',end='')
    time.sleep(4)
    clear()

#Login de usuarios
def login():
    global usuario_logueado
    usuarios_existentes = usuarios()
    claves_existentes = claves()
    while True:
        mostrar_login()
        console.print('\n➾  Ingrese su Nick: ',style='bold #FF7800',end=''); usuario_logueado = input('')
        if comprobar_usuarios(usuario_logueado) == True:
            break
        else:
            clear()
            console.print('\t✘ | Usuario no Registrado | ✘  ', style='bold red')
            time.sleep(1)
            clear()
    pos_clave = usuarios_existentes.index(usuario_logueado)
    while True:
        console.print('\n➾  Ingrese su Clave: ',style='bold #86FF5C',end=''); clave_logueo = input('')
        if clave_logueo == claves_existentes[pos_clave]:
            break
        else:
            clear()
            console.print('\t✘ | Clave incorrecta | ✘  -> Ingresela de nuevo', style='bold red')
            time.sleep(1)
            clear()
            mostrar_login()
            console.print('\n➾  Ingrese su Nick: ',style='bold #FF7800',end='')
            console.print(f'{usuario_logueado}')  

###############################################################################################
#                                      Patalla de carga                                       #
###############################################################################################

def continuar():
    console = Console()
    console.print('\n\nPresione cualquier tecla para continuar...', justify='center', style= 'bold #FFDD1E')
    msvcrt.getch()
    time.sleep(0.5)
    clear()

def mensaje_de_carga():
    console = Console()
    with open('texto\\patalladeincio.txt', 'r', encoding='utf-8') as contenido:
        texto_inicial = contenido.read()
    console.print(texto_inicial, style='bold #1EFF6C', justify="center")

def barra_de_carga():
    print('\n')
    for i in tqdm(range(30),colour='green', bar_format='\t\t\t\t\t\t  Loading... {bar:35} |{l_bar} '):
        time.sleep(0.1)

def pantalla_de_carga():
    mensaje_de_carga()
    barra_de_carga()
    continuar()

###############################################################################################
#                                      Programa principal                                     #
###############################################################################################
def mostrar_menu_logueo():
    with open('texto\\menu_logueo.txt','r',encoding='utf-8') as contenido:
        opciones = contenido.readlines()
        styles = ['bold #00F0FF','bold #70FF70','bold #00F0FF','','bold #00FF00','bold #00BFFF','bold red ','bold #00F0FF']
        for i in range(4):
            console.print(opciones[i],style=styles[i],end='')
        for i in range(4,8):
            console.print(opciones[i],style=styles[i])
            time.sleep(0.1)

def mostrar_register():
    with open('texto\\registro.txt','r',encoding='utf-8') as contenido:
        opciones = contenido.readlines()
        styles = ['bold #00F0FF','bold #00BFFF','bold #00F0FF']
        for i in range(len(opciones)):
            console.print(opciones[i],style=styles[i],end='')

def mostrar_login():
    with open('texto\\logueo.txt','r',encoding='utf-8') as contenido:
        opciones = contenido.readlines()
        styles = ['bold #00F0FF','bold #00FF00','bold #00F0FF']
        for i in range(len(opciones)):
            console.print(opciones[i],style=styles[i],end='')

def programa_principal(): 
    pantalla_de_carga()
    while True:
        usuarios_existentes = usuarios()
        mostrar_menu_logueo()
        console.print('▸▸▸ Ingrese su selección: ',style='bold #9BFFC1',end=''); opcion = input('').strip()  
        while not opcion.isdigit() or int(opcion) not in range(1,4):
            no_valido()
            mostrar_menu_logueo()
            console.print('▸▸▸ Ingrese su selección: ',style='bold #9BFFC1',end=''); opcion = input('').strip() 
        opcion = int(opcion)
        if opcion == 1:
            if usuarios_existentes != []:
                clear()
                login()
                clear()
                Leyenda_de_las_matematicas()
            else:
                clear()
                console.print('\t| No hay usuarios registrados |',style='bold red')
                time.sleep(1)
                clear()
        elif opcion == 2:
            clear()
            register()
            clear()
        else:
            break

programa_principal()