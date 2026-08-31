import os
os.system ('cls')   

es_valido = False
CONSULTA_MEDICA = 25000
URGENCIA = 45000
EXAMEN = 30000

nombre = input('ingrese su nombre\n')
edad = int(input('ingrese su edad\n'))
tipo_atencion = int(input('ingrese tipo de atencion: 1 Consulta médica. 2 Atención de urgencia. 3 Examen médico.\n'))

if tipo_atencion >= 1 and tipo_atencion <= 3:
    es_valido = True
if es_valido:
    print('voy bien')
    if tipo_atencion == 1:
        atencion_str = 'atencion programada'
        precio_atencion = CONSULTA_MEDICA
        
    elif tipo_atencion == 2:
        atencion_str = 'atencion de prioritaria'
        precio_atencion = URGENCIA
    else:
        atencion = "Examen Medico"
        atencion_str = "Examen de diagnostico"
        precio_atencion = EXAMEN
        #desclasificar segun edad
        if edad < 12:
            descuento = 0.20
        elif edad >=12 and edad <= 64:
            descuento = 0
        else:
            descuento = 0.15
        valor_descuento = precio_atencion * descuento
        valor_final = precio_atencion - valor_descuento
        
        print