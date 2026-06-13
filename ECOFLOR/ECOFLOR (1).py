# ============================================================
# ECOFLOR - SISTEMA DE GESTIÓN DE COSECHAS
# Curso: Fundamentos de Programación - CIIN1205P
# ============================================================

fechas_c   = []
viveros_c  = []
bonches_c  = []
rosas_c    = []
m50_c      = []
m60_c      = []
m70_c      = []
rojo_c     = []
rosado_c   = []
blanco_c   = []
amarillo_c = []
cal_a_c    = []
cal_b_c    = []
obs_c      = []

fechas_i   = []
viveros_i  = []
tipos_i    = []
detalles_i = []
impactos_i = []
obs_i      = []

ARCHIVO_COSECHAS    = "cosechas.txt"
ARCHIVO_INCIDENCIAS = "incidencias.txt"


def leer_fecha():
    while True:
        entrada = input("  Fecha (dd/mm/aaaa): ").strip()
        partes = entrada.split("/")
        if len(partes) != 3:
            print("  Error: use el formato dd/mm/aaaa (ejemplo: 15/05/2026).")
            continue
        if not partes[0].isdigit() or not partes[1].isdigit() or not partes[2].isdigit():
            print("  Error: solo dígitos separados por / (ejemplo: 15/05/2026).")
            continue
        dia  = int(partes[0])
        mes  = int(partes[1])
        anio = int(partes[2])
        if dia < 1 or dia > 31:
            print("  Error: día inválido. Debe ser entre 1 y 31.")
            continue
        if mes < 1 or mes > 12:
            print("  Error: mes inválido. Debe ser entre 1 y 12.")
            continue
        if anio < 2000 or anio > 2100:
            print("  Error: año inválido. Use un año entre 2000 y 2100.")
            continue
        return entrada


def leer_entero_positivo(mensaje):
    while True:
        entrada = input(mensaje).strip()
        if not entrada.isdigit():
            print("  Error: ingrese solo dígitos enteros (ejemplo: 25).")
            continue
        valor = int(entrada)
        if valor >= 1:
            return valor
        print("  Error: el número debe ser mayor o igual a 1.")


def leer_entero_no_negativo(mensaje):
    while True:
        entrada = input(mensaje).strip()
        if not entrada.isdigit():
            print("  Error: ingrese solo dígitos enteros (ejemplo: 5).")
            continue
        valor = int(entrada)
        if valor >= 0:
            return valor
        print("  Error: el número debe ser mayor o igual a 0.")


def leer_opcion(mensaje, opciones_validas):
    while True:
        entrada = input(mensaje).strip()
        if entrada in opciones_validas:
            return entrada
        print("  Error: opción inválida. Opciones válidas: " + ", ".join(opciones_validas))


def leer_no_vacio(mensaje):
    while True:
        entrada = input(mensaje).strip()
        if entrada != "":
            return entrada
        print("  Error: este campo no puede estar vacío. Escriba algo.")


def leer_bloque_suma(campos, total):
    while True:
        valores = []
        k = 0
        while k < len(campos):
            v = leer_entero_no_negativo("  " + campos[k] + ": ")
            valores.append(v)
            k = k + 1
        suma = 0
        k = 0
        while k < len(valores):
            suma = suma + valores[k]
            k = k + 1
        if suma == total:
            print("  Suma correcta: " + str(suma))
            return valores
        print("  Error: la suma es " + str(suma) + " pero debe ser " + str(total) + ". Ingrese de nuevo.")


def cargar_cosechas():
    global fechas_c, viveros_c, bonches_c, rosas_c
    global m50_c, m60_c, m70_c
    global rojo_c, rosado_c, blanco_c, amarillo_c
    global cal_a_c, cal_b_c, obs_c

    fechas_c   = []
    viveros_c  = []
    bonches_c  = []
    rosas_c    = []
    m50_c      = []
    m60_c      = []
    m70_c      = []
    rojo_c     = []
    rosado_c   = []
    blanco_c   = []
    amarillo_c = []
    cal_a_c    = []
    cal_b_c    = []
    obs_c      = []

    try:
        archivo = open(ARCHIVO_COSECHAS, "r", encoding="utf-8")
        linea = archivo.readline()
        while linea != "":
            p = linea.strip().split(";")
            if len(p) == 14:
                fechas_c.append(p[0])
                viveros_c.append(p[1])
                bonches_c.append(int(p[2]))
                rosas_c.append(int(p[3]))
                m50_c.append(int(p[4]))
                m60_c.append(int(p[5]))
                m70_c.append(int(p[6]))
                rojo_c.append(int(p[7]))
                rosado_c.append(int(p[8]))
                blanco_c.append(int(p[9]))
                amarillo_c.append(int(p[10]))
                cal_a_c.append(int(p[11]))
                cal_b_c.append(int(p[12]))
                obs_c.append(p[13])
            linea = archivo.readline()
        archivo.close()
        print("  " + ARCHIVO_COSECHAS + " cargado: " + str(len(fechas_c)) + " registros.")
    except FileNotFoundError:
        print("  " + ARCHIVO_COSECHAS + " no existe aún (0 registros).")


def guardar_cosechas():
    archivo = open(ARCHIVO_COSECHAS, "w", encoding="utf-8")
    i = 0
    while i < len(fechas_c):
        linea = (fechas_c[i] + ";" + viveros_c[i] + ";" +
                 str(bonches_c[i]) + ";" + str(rosas_c[i]) + ";" +
                 str(m50_c[i]) + ";" + str(m60_c[i]) + ";" + str(m70_c[i]) + ";" +
                 str(rojo_c[i]) + ";" + str(rosado_c[i]) + ";" +
                 str(blanco_c[i]) + ";" + str(amarillo_c[i]) + ";" +
                 str(cal_a_c[i]) + ";" + str(cal_b_c[i]) + ";" +
                 obs_c[i] + "\n")
        archivo.write(linea)
        i = i + 1
    archivo.close()


def cargar_incidencias():
    global fechas_i, viveros_i, tipos_i, detalles_i, impactos_i, obs_i

    fechas_i   = []
    viveros_i  = []
    tipos_i    = []
    detalles_i = []
    impactos_i = []
    obs_i      = []

    try:
        archivo = open(ARCHIVO_INCIDENCIAS, "r", encoding="utf-8")
        linea = archivo.readline()
        while linea != "":
            p = linea.strip().split(";")
            if len(p) == 6:
                fechas_i.append(p[0])
                viveros_i.append(p[1])
                tipos_i.append(p[2])
                detalles_i.append(p[3])
                impactos_i.append(p[4])
                obs_i.append(p[5])
            linea = archivo.readline()
        archivo.close()
        print("  " + ARCHIVO_INCIDENCIAS + " cargado: " + str(len(fechas_i)) + " incidencias.")
    except FileNotFoundError:
        print("  " + ARCHIVO_INCIDENCIAS + " no existe aún (0 incidencias).")


def guardar_incidencias():
    archivo = open(ARCHIVO_INCIDENCIAS, "w", encoding="utf-8")
    i = 0
    while i < len(fechas_i):
        linea = (fechas_i[i] + ";" + viveros_i[i] + ";" + tipos_i[i] + ";" +
                 detalles_i[i] + ";" + impactos_i[i] + ";" + obs_i[i] + "\n")
        archivo.write(linea)
        i = i + 1
    archivo.close()


def pedir_vivero():
    print("\n  Vivero:")
    print("    1 - Vivero A")
    print("    2 - Vivero B")
    print("    3 - Ambos viveros")
    op = leer_opcion("  Seleccione (1/2/3): ", ["1", "2", "3"])
    if op == "1":
        return "Vivero A"
    elif op == "2":
        return "Vivero B"
    else:
        return "Ambos"


def pedir_periodo():
    print("\n  Período:")
    print("    1 - Todo el historial")
    print("    2 - Por año")
    print("    3 - Por mes y año")
    op = leer_opcion("  Seleccione (1/2/3): ", ["1", "2", "3"])

    mes  = 0
    anio = 0

    if op == "2":
        anio     = leer_entero_positivo("  Año (ejemplo 2026): ")
        etiqueta = "Año " + str(anio)

    elif op == "3":
        mes  = int(leer_opcion("  Mes (1-12): ",
                               ["1","2","3","4","5","6","7","8","9","10","11","12"]))
        anio = leer_entero_positivo("  Año (ejemplo 2026): ")
        nombres_mes = ["Enero","Febrero","Marzo","Abril","Mayo","Junio",
                       "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"]
        etiqueta = nombres_mes[mes - 1] + " " + str(anio)

    else:
        etiqueta = "Todo el historial"

    return etiqueta, mes, anio, op


def fecha_es_menor(fecha_a, fecha_b):
    pa = fecha_a.split("/")
    pb = fecha_b.split("/")
    da = int(pa[0])
    ma = int(pa[1])
    aa = int(pa[2])
    db = int(pb[0])
    mb = int(pb[1])
    ab = int(pb[2])
    if aa != ab:
        return aa < ab
    if ma != mb:
        return ma < mb
    return da < db


def filtrar_cosechas(vivero, op_periodo, mes, anio):
    indices = []
    i = 0
    while i < len(fechas_c):
        if vivero != "Ambos" and viveros_c[i] != vivero:
            i = i + 1
            continue
        partes = fechas_c[i].split("/")
        mi = int(partes[1])
        ai = int(partes[2])
        if op_periodo == "2" and ai != anio:
            i = i + 1
            continue
        if op_periodo == "3" and (mi != mes or ai != anio):
            i = i + 1
            continue
        indices.append(i)
        i = i + 1
    return indices


def filtrar_incidencias(vivero, op_periodo, mes, anio):
    indices = []
    i = 0
    while i < len(fechas_i):
        if vivero != "Ambos" and viveros_i[i] != vivero:
            i = i + 1
            continue
        partes = fechas_i[i].split("/")
        mi = int(partes[1])
        ai = int(partes[2])
        if op_periodo == "2" and ai != anio:
            i = i + 1
            continue
        if op_periodo == "3" and (mi != mes or ai != anio):
            i = i + 1
            continue
        indices.append(i)
        i = i + 1
    return indices


def ordenar_burbuja(indices, arreglo_fechas):
    n = len(indices)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            if not fecha_es_menor(arreglo_fechas[indices[j]], arreglo_fechas[indices[j + 1]]):
                aux            = indices[j]
                indices[j]     = indices[j + 1]
                indices[j + 1] = aux
            j = j + 1
        i = i + 1
    return indices


def registrar_cosecha():
    print("\n=====================================")
    print("  OPCIÓN 1 — REGISTRAR COSECHA")
    print("=====================================\n")

    fecha   = leer_fecha()
    vivero  = pedir_vivero()
    bonches = leer_entero_positivo("  Total de bonches cosechados: ")
    rosas   = bonches * 24
    print("  Rosas calculadas: " + str(bonches) + " x 24 = " + str(rosas))

    print("\n  Distribución por MEDIDA (suma debe ser " + str(bonches) + "):")
    vals_medida = leer_bloque_suma(["50 cm", "60 cm", "70-90 cm"], bonches)
    m50 = vals_medida[0]
    m60 = vals_medida[1]
    m70 = vals_medida[2]

    print("\n  Distribución por COLOR (suma debe ser " + str(bonches) + "):")
    vals_color = leer_bloque_suma(["Rojo", "Rosado", "Blanco", "Amarillo"], bonches)
    rojo     = vals_color[0]
    rosado   = vals_color[1]
    blanco   = vals_color[2]
    amarillo = vals_color[3]

    print("\n  Distribución por CALIDAD (suma debe ser " + str(bonches) + "):")
    vals_cal = leer_bloque_suma(["Calidad A", "Calidad B"], bonches)
    cal_a = vals_cal[0]
    cal_b = vals_cal[1]

    obs = input("  Observación (opcional, Enter para omitir): ").strip()

    print("\n=====================================")
    print("  RESUMEN DE COSECHA")
    print("=====================================")
    print("  Fecha   : " + fecha)
    print("  Vivero  : " + vivero)
    print("  Bonches : " + str(bonches) + "  |  Rosas: " + str(rosas))
    print("  Medidas : 50cm=" + str(m50) + "  60cm=" + str(m60) + "  70-90cm=" + str(m70))
    print("  Colores : Rojo=" + str(rojo) + "  Rosado=" + str(rosado) +
          "  Blanco=" + str(blanco) + "  Amarillo=" + str(amarillo))
    print("  Calidad : A=" + str(cal_a) + "  B=" + str(cal_b))
    if obs != "":
        print("  Obs     : " + obs)
    else:
        print("  Obs     : (sin observación)")
    print("=====================================")

    op = leer_opcion("  1-Guardar  2-Cancelar  → ", ["1", "2"])
    if op == "1":
        fechas_c.append(fecha)
        viveros_c.append(vivero)
        bonches_c.append(bonches)
        rosas_c.append(rosas)
        m50_c.append(m50)
        m60_c.append(m60)
        m70_c.append(m70)
        rojo_c.append(rojo)
        rosado_c.append(rosado)
        blanco_c.append(blanco)
        amarillo_c.append(amarillo)
        cal_a_c.append(cal_a)
        cal_b_c.append(cal_b)
        obs_c.append(obs)
        guardar_cosechas()
        print("  Cosecha guardada. Total registros: " + str(len(fechas_c)))
    else:
        print("  Registro cancelado.")


def ver_historial():
    print("\n=====================================")
    print("  OPCIÓN 2 — VER HISTORIAL")
    print("=====================================")

    vivero                         = pedir_vivero()
    etiqueta, mes, anio, op_periodo = pedir_periodo()

    indices = filtrar_cosechas(vivero, op_periodo, mes, anio)
    indices = ordenar_burbuja(indices, fechas_c)

    if len(indices) == 0:
        print("  No hay registros para los filtros seleccionados.")
        return

    print("\n  Vivero: " + vivero + "  |  Período: " + etiqueta)
    print("  " + "-" * 80)
    print("  Fecha        Viv  Bon  Rosas  50   60   70+  Rj   Rs   Bl   Am   A    B")
    print("  " + "-" * 80)

    t_bon = 0
    t_ros = 0
    t_m50 = 0
    t_m60 = 0
    t_m70 = 0
    t_rj  = 0
    t_rs  = 0
    t_bl  = 0
    t_am  = 0
    t_a   = 0
    t_b   = 0

    p = 0
    while p < len(indices):
        idx = indices[p]
        if viveros_c[idx] == "Vivero A":
            viv_letra = "A"
        else:
            viv_letra = "B"
        print("  " +
              fechas_c[idx].ljust(12) +
              viv_letra.ljust(5) +
              str(bonches_c[idx]).rjust(4) +
              str(rosas_c[idx]).rjust(7) +
              str(m50_c[idx]).rjust(5) +
              str(m60_c[idx]).rjust(5) +
              str(m70_c[idx]).rjust(5) +
              str(rojo_c[idx]).rjust(5) +
              str(rosado_c[idx]).rjust(5) +
              str(blanco_c[idx]).rjust(5) +
              str(amarillo_c[idx]).rjust(5) +
              str(cal_a_c[idx]).rjust(5) +
              str(cal_b_c[idx]).rjust(5))
        t_bon = t_bon + bonches_c[idx]
        t_ros = t_ros + rosas_c[idx]
        t_m50 = t_m50 + m50_c[idx]
        t_m60 = t_m60 + m60_c[idx]
        t_m70 = t_m70 + m70_c[idx]
        t_rj  = t_rj  + rojo_c[idx]
        t_rs  = t_rs  + rosado_c[idx]
        t_bl  = t_bl  + blanco_c[idx]
        t_am  = t_am  + amarillo_c[idx]
        t_a   = t_a   + cal_a_c[idx]
        t_b   = t_b   + cal_b_c[idx]
        p = p + 1

    print("  " + "-" * 80)
    print("  TOTALES           " +
          str(t_bon).rjust(4) +
          str(t_ros).rjust(7) +
          str(t_m50).rjust(5) +
          str(t_m60).rjust(5) +
          str(t_m70).rjust(5) +
          str(t_rj).rjust(5) +
          str(t_rs).rjust(5) +
          str(t_bl).rjust(5) +
          str(t_am).rjust(5) +
          str(t_a).rjust(5) +
          str(t_b).rjust(5))
    print("\n  Registros mostrados: " + str(len(indices)))

    while True:
        busqueda = input("\n  Buscar por fecha exacta (dd/mm/aaaa) o Enter para volver: ").strip()
        if busqueda == "":
            break
        encontrado = False
        b = 0
        while b < len(indices):
            idx = indices[b]
            if fechas_c[idx] == busqueda:
                print("\n  Resultado — " + busqueda + ":")
                print("  Vivero  : " + viveros_c[idx])
                print("  Bonches : " + str(bonches_c[idx]) + "  |  Rosas: " + str(rosas_c[idx]))
                print("  Medidas : 50cm=" + str(m50_c[idx]) +
                      "  60cm=" + str(m60_c[idx]) +
                      "  70-90cm=" + str(m70_c[idx]))
                print("  Colores : Rojo=" + str(rojo_c[idx]) +
                      "  Rosado=" + str(rosado_c[idx]) +
                      "  Blanco=" + str(blanco_c[idx]) +
                      "  Amarillo=" + str(amarillo_c[idx]))
                print("  Calidad : A=" + str(cal_a_c[idx]) + "  B=" + str(cal_b_c[idx]))
                if obs_c[idx] != "":
                    print("  Obs     : " + obs_c[idx])
                else:
                    print("  Obs     : (sin observación)")
                encontrado = True
                break
            b = b + 1
        if not encontrado:
            print("  No se encontró ningún registro con esa fecha.")


def registrar_incidencia():
    print("\n=====================================")
    print("  OPCIÓN 3 — REGISTRAR INCIDENCIA")
    print("=====================================\n")

    fecha  = leer_fecha()
    vivero = pedir_vivero()

    print("\n  Tipo de incidencia:")
    print("    1 - Actividad no realizada")
    print("    2 - Plaga o enfermedad")
    print("    3 - Daño por clima o infraestructura")
    print("    4 - Otra")
    op_tipo = leer_opcion("  Seleccione (1/2/3/4): ", ["1", "2", "3", "4"])
    if op_tipo == "1":
        tipo = "Actividad no realizada"
    elif op_tipo == "2":
        tipo = "Plaga o enfermedad"
    elif op_tipo == "3":
        tipo = "Daño clima/infraestructura"
    else:
        tipo = "Otra"

    detalle = leer_no_vacio("  Detalle de la incidencia (obligatorio): ")

    print("\n  Nivel de impacto:")
    print("    1 - Bajo   2 - Medio   3 - Alto")
    op_imp = leer_opcion("  Seleccione (1/2/3): ", ["1", "2", "3"])
    if op_imp == "1":
        impacto = "Bajo"
    elif op_imp == "2":
        impacto = "Medio"
    else:
        impacto = "Alto"

    obs = input("  Observación (opcional, Enter para omitir): ").strip()

    print("\n=====================================")
    print("  RESUMEN DE INCIDENCIA")
    print("=====================================")
    print("  Fecha   : " + fecha)
    print("  Vivero  : " + vivero)
    print("  Tipo    : " + tipo)
    print("  Detalle : " + detalle)
    print("  Impacto : " + impacto)
    if obs != "":
        print("  Obs     : " + obs)
    else:
        print("  Obs     : (sin observación)")
    print("=====================================")

    op = leer_opcion("  1-Guardar  2-Cancelar  → ", ["1", "2"])
    if op == "1":
        fechas_i.append(fecha)
        viveros_i.append(vivero)
        tipos_i.append(tipo)
        detalles_i.append(detalle)
        impactos_i.append(impacto)
        obs_i.append(obs)
        guardar_incidencias()
        print("  Incidencia guardada. Total: " + str(len(fechas_i)))
    else:
        print("  Registro cancelado.")


def analisis_integral():
    print("\n=====================================")
    print("  OPCIÓN 4 — ANÁLISIS INTEGRAL")
    print("=====================================")

    vivero                         = pedir_vivero()
    etiqueta, mes, anio, op_periodo = pedir_periodo()

    indices_c   = filtrar_cosechas(vivero, op_periodo, mes, anio)
    indices_inc = filtrar_incidencias(vivero, op_periodo, mes, anio)

    print("\n  Vivero: " + vivero + "  |  Período: " + etiqueta)

    print("-------------------------------------")
    print("  COSECHAS")
    print("-------------------------------------")

    total_bon = 0
    pct_b     = 0

    if len(indices_c) == 0:
        print("  Sin registros de cosechas en este período.")
    else:
        total_ros = 0
        total_m50 = 0
        total_m60 = 0
        total_m70 = 0
        total_rj  = 0
        total_rs  = 0
        total_bl  = 0
        total_am  = 0
        total_a   = 0
        total_b   = 0

        p = 0
        while p < len(indices_c):
            idx       = indices_c[p]
            total_bon = total_bon + bonches_c[idx]
            total_ros = total_ros + rosas_c[idx]
            total_m50 = total_m50 + m50_c[idx]
            total_m60 = total_m60 + m60_c[idx]
            total_m70 = total_m70 + m70_c[idx]
            total_rj  = total_rj  + rojo_c[idx]
            total_rs  = total_rs  + rosado_c[idx]
            total_bl  = total_bl  + blanco_c[idx]
            total_am  = total_am  + amarillo_c[idx]
            total_a   = total_a   + cal_a_c[idx]
            total_b   = total_b   + cal_b_c[idx]
            p = p + 1

        promedio = round(total_bon / len(indices_c), 2)

        medida_max = "50 cm"
        maximo_med = total_m50
        if total_m60 > maximo_med:
            medida_max = "60 cm"
            maximo_med = total_m60
        if total_m70 > maximo_med:
            medida_max = "70-90 cm"

        color_max  = "Rojo"
        
        maximo_col = total_rj
        if total_rs > maximo_col:
            color_max  = "Rosado"
            maximo_col = total_rs
        if total_bl > maximo_col:
            color_max  = "Blanco"
            maximo_col = total_bl
        if total_am > maximo_col:
            color_max  = "Amarillo"

        pct_a = (total_a * 100) // total_bon
        pct_b = 100 - pct_a

        print("  Registros analizados : " + str(len(indices_c)))
        print("  Total bonches        : " + str(total_bon))
        print("  Total rosas          : " + str(total_ros))
        print("  Promedio bonches/reg : " + str(promedio))
        print("  Medida más producida : " + medida_max)
        print("  Color más frecuente  : " + color_max)
        print("  % Calidad A          : " + str(pct_a) + "%")
        print("  % Calidad B          : " + str(pct_b) + "%")

    print("-------------------------------------")
    print("  INCIDENCIAS")
    print("-------------------------------------")

    plagas    = 0
    total_inc = len(indices_inc)

    if total_inc == 0:
        print("  Sin incidencias en este período.")
    else:
        tipos_conocidos = ["Actividad no realizada",
                           "Plaga o enfermedad",
                           "Daño clima/infraestructura",
                           "Otra"]
        conteos_tipo    = [0, 0, 0, 0]

        p = 0
        while p < len(indices_inc):
            idx = indices_inc[p]
            t   = tipos_i[idx]
            j   = 0
            while j < len(tipos_conocidos):
                if tipos_conocidos[j] == t:
                    conteos_tipo[j] = conteos_tipo[j] + 1
                    break
                j = j + 1
            p = p + 1

        tipo_max_nombre = tipos_conocidos[0]
        tipo_max_conteo = conteos_tipo[0]
        j = 1
        while j < len(tipos_conocidos):
            if conteos_tipo[j] > tipo_max_conteo:
                tipo_max_conteo = conteos_tipo[j]
                tipo_max_nombre = tipos_conocidos[j]
            j = j + 1

        cont_va = 0
        cont_vb = 0
        p = 0
        while p < len(indices_inc):
            idx = indices_inc[p]
            if viveros_i[idx] == "Vivero A":
                cont_va = cont_va + 1
            else:
                cont_vb = cont_vb + 1
            p = p + 1

        if cont_va >= cont_vb:
            viv_max = "Vivero A"
        else:
            viv_max = "Vivero B"

        copia = []
        p = 0
        while p < len(indices_inc):
            copia.append(indices_inc[p])
            p = p + 1
        copia         = ordenar_burbuja(copia, fechas_i)
        ultima_fecha  = fechas_i[copia[len(copia) - 1]]

        plagas = conteos_tipo[1]

        print("  Incidencias totales  : " + str(total_inc))
        print("  Tipo más frecuente   : " + tipo_max_nombre)
        print("  Vivero más afectado  : " + viv_max)
        print("  Última incidencia    : " + ultima_fecha)

    print("-------------------------------------")
    print("  RECOMENDACIÓN")
    print("-------------------------------------")
    hay_alerta = False

    if len(indices_c) > 0 and total_bon > 0 and pct_b > 20:
        print("  Revisar proceso de corte. Calidad B supera el 20%.")
        hay_alerta = True

    if total_inc > 0:
        if plagas * 2 > total_inc:
            print("  Más del 50% de incidencias son plagas. Aplicar control fitosanitario.")
            hay_alerta = True

    if not hay_alerta:
        print("  Producción estable. Sin alertas en el período.")

    print("=====================================")
    input("\n  [Presione Enter para volver al menú]")


def ver_incidencias():
    print("\n=====================================")
    print("  OPCIÓN 5 — VER INCIDENCIAS")
    print("=====================================")

    vivero                         = pedir_vivero()
    etiqueta, mes, anio, op_periodo = pedir_periodo()

    indices = filtrar_incidencias(vivero, op_periodo, mes, anio)
    indices = ordenar_burbuja(indices, fechas_i)

    if len(indices) == 0:
        print("  No hay incidencias para los filtros seleccionados.")
        return

    print("\n  Vivero: " + vivero + "  |  Período: " + etiqueta)
    print("  " + "-" * 72)
    print("  Fecha        Viv  Tipo                        Impacto  Detalle")
    print("  " + "-" * 72)

    p = 0
    while p < len(indices):
        idx = indices[p]
        if viveros_i[idx] == "Vivero A":
            viv_letra = "A"
        else:
            viv_letra = "B"

        detalle_corto = detalles_i[idx]
        if len(detalle_corto) > 20:
            detalle_corto = detalle_corto[0:20]

        print("  " +
              fechas_i[idx].ljust(12) +
              viv_letra.ljust(5) +
              tipos_i[idx].ljust(28) +
              impactos_i[idx].ljust(9) +
              detalle_corto)
        p = p + 1

    print("  " + "-" * 72)
    print("\n  Total incidencias mostradas: " + str(len(indices)))


def generar_datos_prueba():
    archivo_tiene_datos = False
    try:
        archivo = open(ARCHIVO_COSECHAS, "r", encoding="utf-8")
        primera_linea = archivo.readline()
        archivo.close()
        if primera_linea.strip() != "":
            archivo_tiene_datos = True
    except FileNotFoundError:
        archivo_tiene_datos = False

    if archivo_tiene_datos:
        return

    datos_c = [
        "01/01/2026;Vivero A;20;480;8;7;5;10;5;3;2;19;1;inicio año",
        "03/01/2026;Vivero B;22;528;9;8;5;11;6;3;2;21;1;",
        "05/01/2026;Vivero A;18;432;6;8;4;9;4;3;2;17;1;",
        "07/01/2026;Vivero B;25;600;10;10;5;12;8;3;2;23;2;",
        "10/01/2026;Vivero A;30;720;10;12;8;14;9;4;3;28;2;",
        "12/01/2026;Vivero B;20;480;7;8;5;10;5;3;2;19;1;",
        "15/01/2026;Vivero A;24;576;8;10;6;12;7;3;2;22;2;",
        "17/01/2026;Vivero B;28;672;10;11;7;14;8;4;2;26;2;",
        "20/01/2026;Vivero A;22;528;8;9;5;11;6;3;2;20;2;",
        "22/01/2026;Vivero B;26;624;10;10;6;13;7;4;2;24;2;",
        "25/01/2026;Vivero A;20;480;7;8;5;10;5;3;2;19;1;",
        "27/01/2026;Vivero B;24;576;9;10;5;12;7;3;2;22;2;",
        "01/02/2026;Vivero A;18;432;6;8;4;9;4;3;2;17;1;",
        "03/02/2026;Vivero B;22;528;8;9;5;11;6;3;2;20;2;",
        "06/02/2026;Vivero A;25;600;9;10;6;12;8;3;2;23;2;",
        "08/02/2026;Vivero B;20;480;7;8;5;10;5;3;2;19;1;",
        "10/02/2026;Vivero A;30;720;12;11;7;15;9;4;2;28;2;buen clima",
        "12/02/2026;Vivero B;28;672;10;11;7;14;8;4;2;26;2;",
        "15/02/2026;Vivero A;22;528;8;9;5;11;6;3;2;20;2;",
        "17/02/2026;Vivero B;24;576;9;10;5;12;7;3;2;22;2;",
        "20/02/2026;Vivero A;20;480;7;8;5;10;5;3;2;19;1;",
        "22/02/2026;Vivero B;26;624;10;10;6;13;7;4;2;24;2;",
        "01/03/2026;Vivero A;22;528;8;9;5;11;6;3;2;20;2;",
        "03/03/2026;Vivero B;24;576;9;10;5;12;7;3;2;22;2;",
        "05/03/2026;Vivero A;18;432;6;8;4;9;4;3;2;17;1;",
        "08/03/2026;Vivero B;28;672;10;11;7;14;8;4;2;26;2;",
        "10/03/2026;Vivero A;25;600;9;10;6;12;8;3;2;23;2;",
        "12/03/2026;Vivero B;20;480;7;8;5;10;5;3;2;19;1;",
        "15/03/2026;Vivero A;30;720;12;11;7;15;9;4;2;28;2;",
        "17/03/2026;Vivero B;22;528;8;9;5;11;6;3;2;20;2;",
        "20/03/2026;Vivero A;24;576;9;10;5;12;7;3;2;22;2;",
        "22/03/2026;Vivero B;26;624;10;10;6;13;7;4;2;24;2;",
        "01/04/2026;Vivero A;20;480;7;8;5;10;5;3;2;19;1;",
        "03/04/2026;Vivero B;22;528;8;9;5;11;6;3;2;20;2;",
        "06/04/2026;Vivero A;25;600;9;10;6;12;8;3;2;23;2;",
        "08/04/2026;Vivero B;28;672;10;11;7;14;8;4;2;26;2;",
        "10/04/2026;Vivero A;18;432;6;8;4;9;4;3;2;17;1;",
        "12/04/2026;Vivero B;30;720;12;11;7;15;9;4;2;28;2;",
        "15/04/2026;Vivero A;22;528;8;9;5;11;6;3;2;20;2;",
        "17/04/2026;Vivero B;24;576;9;10;5;12;7;3;2;22;2;",
        "01/05/2026;Vivero A;20;480;8;7;5;10;5;3;2;19;1;lluvia leve",
        "05/05/2026;Vivero B;25;600;10;10;5;12;8;3;2;23;2;",
        "08/05/2026;Vivero A;18;432;6;8;4;9;4;3;2;17;1;",
        "10/05/2026;Vivero B;22;528;8;9;5;11;6;3;2;20;2;",
        "12/05/2026;Vivero A;18;432;6;8;4;9;4;3;2;17;1;",
        "15/05/2026;Vivero B;30;720;12;11;7;15;9;4;2;28;2;",
        "18/05/2026;Vivero B;22;528;8;9;5;11;6;3;2;20;2;trips",
        "20/05/2026;Vivero A;25;600;9;10;6;12;8;3;2;23;2;",
        "22/05/2026;Vivero B;28;672;10;11;7;14;8;4;2;26;2;",
        "25/05/2026;Vivero A;30;720;10;12;8;14;9;4;3;28;2;tarde soleada",
        "27/05/2026;Vivero B;24;576;9;10;5;12;7;3;2;22;2;",
        "29/05/2026;Vivero A;22;528;8;9;5;11;6;3;2;20;2;",
    ]

    archivo = open(ARCHIVO_COSECHAS, "w", encoding="utf-8")
    k = 0
    while k < len(datos_c):
        archivo.write(datos_c[k] + "\n")
        k = k + 1
    archivo.close()

    datos_i = [
        "05/01/2026;Vivero B;Plaga o enfermedad;Acaros en tallos;Medio;revisar",
        "10/02/2026;Vivero A;Daño clima/infraestructura;Granizo leve;Bajo;",
        "17/02/2026;Vivero B;Actividad no realizada;Fumigacion no realizada;Alto;reprogramar",
        "01/03/2026;Vivero A;Plaga o enfermedad;Pulgon en hojas;Medio;",
        "15/03/2026;Vivero B;Otra;Falta de personal;Bajo;",
        "06/04/2026;Vivero A;Daño clima/infraestructura;Viento fuerte;Medio;",
        "12/04/2026;Vivero B;Plaga o enfermedad;Mosca blanca;Alto;urgente",
        "18/05/2026;Vivero B;Plaga o enfermedad;Trips en Vivero B;Alto;revisar fumigacion",
    ]

    archivo = open(ARCHIVO_INCIDENCIAS, "w", encoding="utf-8")
    k = 0
    while k < len(datos_i):
        archivo.write(datos_i[k] + "\n")
        k = k + 1
    archivo.close()

    print("  Datos de prueba creados: 52 cosechas, 8 incidencias.")


def menu_principal():
    while True:
        print("\n=====================================")
        print("  ECOFLOR — GESTIÓN DE COSECHAS")
        print("=====================================")
        print("  Registros cargados: " + str(len(fechas_c)))
        print()
        print("  1. Registrar cosecha")
        print("  2. Ver historial de cosechas")
        print("  3. Registrar incidencia")
        print("  4. Análisis integral")
        print("  5. Ver incidencias")
        print("  6. Salir")
        print("=====================================")
        op = leer_opcion("  Seleccione una opción (1-6): ", ["1","2","3","4","5","6"])

        if op == "1":
            registrar_cosecha()
        elif op == "2":
            ver_historial()
        elif op == "3":
            registrar_incidencia()
        elif op == "4":
            analisis_integral()
        elif op == "5":
            ver_incidencias()
        elif op == "6":
            confirmar = leer_opcion("  ¿Seguro que desea salir? (s/n): ", ["s", "n"])
            if confirmar == "s":
                guardar_cosechas()
                guardar_incidencias()
                print("  Datos guardados.")
                print("  Hasta pronto!")
                break


print("  Iniciando ECOFLOR...")
generar_datos_prueba()
cargar_cosechas()
cargar_incidencias()
menu_principal()