


ofertas = [
    {
        "identificacion": 1,
        "titulo": "Técnico en corte de carne",
        "descripcion": "Se busca técnico en corte y comercialización de carne",
        "candidatos": []
    }
]


candidatos = [
    {
        "identificacion": 1,
        "nombre": "Edward Klingher",
        "telefono": "3168247160",
        "documento": "1087835349",
        "perfil": "Técnico en corte de carne"
    }
]


while True:
    print("""
    ========================================
    |     MENÚ - SISTEMA DE OFERTAS        |
    ========================================
    1. Registrar oferta
    2. Registrar candidato
    3. Asignar candidato a oferta
    4. Consultar ofertas y sus candidatos
    5. Editar oferta
    6. Eliminar oferta
    7. Editar candidato
    8. Eliminar candidato
    9. Salir
    """)

    opcion = input("Elige una opción: ")

    # Registrar oferta
    if opcion == "1":
        titulo = input("Título de la oferta: ")
        descripcion = input("Descripción de la oferta: ") 
        nueva_oferta = {
            "id": len(ofertas) + 1,
            "titulo": titulo,
            "descripcion": descripcion,
            "candidatos": []
        }
        ofertas.append(nueva_oferta)
        print(f'Oferta "{titulo}" registrada con ID {nueva_oferta["identificacion"]}.')

    # Registrar candidato
    elif opcion == "2":
        nombre = input("Nombre del candidato: ")
        telefono = input("Teléfono del candidato: ")
        documento = input("Documento: ")
        perfil = input("Perfil laboral: ")
        
        nuevo_candidato = {
            "identificacion": len(candidatos) + 1,
            "nombre": nombre,
            "telefono": telefono,
            "documento": documento,
            "perfil": perfil
        }
        candidatos.append(nuevo_candidato)
        print(f'Candidato "{nombre}" registrado con ID {nuevo_candidato["identificacion"]}.')

    # Asignar candidato a oferta
    elif opcion == "3":
        id_oferta = int(input("ID de la oferta: "))
        id_candidato = int(input("ID del candidato: "))

        oferta = next((oferta for oferta in ofertas if oferta["identificacion"] == id_oferta), None)
        if oferta:
            oferta["candidatos"].append(id_candidato)
            print(f'Candidato {id_candidato} asignado a la oferta "{oferta["titulo"]}".')
        else:
            print("Oferta no encontrada.")

    
    elif opcion == "4":
        for oferta in ofertas:
            print(f'Oferta: {oferta["titulo"]} ({oferta["descripcion"]})')
            if oferta["candidatos"]:
                print("Candidatos inscritos:")
                for id_candidato in oferta["candidatos"]:
                    candidatos = next((c for c in candidatos if c["identificacion"] == id_candidato), None)
                    if candidatos:
                        print(f'{candidatos["nombre"]} ({candidatos["perfil"]})')
            else:
                print("No tiene candidatos aún.")

    # Editar oferta
    elif opcion == "5":
        id_oferta = int(input("ID de la oferta a editar: "))
        oferta = next((o for o in ofertas if o["identificacion"] == id_oferta), None)
        if oferta:
            oferta["titulo"] = input("Nuevo título: ")
            oferta["descripcion"] = input("Nueva descripción: ")
            print("Oferta actualizada con éxito.")
        else:
            print("Oferta no encontrada.")

    # Eliminar oferta
    elif opcion == "6":
        id_oferta = int(input("ID de la oferta a eliminar: "))
        oferta = next((o for o in ofertas if o["identificacion"] == id_oferta), None)
        if oferta:
            ofertas.remove(oferta)
            print(f"Oferta con ID {id_oferta} eliminada.")
        else:
            print("Oferta no encontrada.")

    # Editar candidato
    elif opcion == "7":
        id_candidato = int(input("ID del candidato a editar: "))
        candidatos = next((c for c in candidatos if c["identificacion"] == id_candidato), None)
        if candidatos:
            candidatos["nombre"] = input("Nuevo nombre: ")
            candidatos["telefono"] = input("Nuevo teléfono: ")
            candidatos["documento"] = input("Nuevo documento: ")
            candidatos["perfil"] = input("Nuevo perfil: ")
            print("Candidato actualizado con éxito.")
        else:
            print("Candidato no encontrado.")

    # Eliminar candidato
    elif opcion == "8":
        id_candidato = int(input("ID del candidato a eliminar: "))
        candidatos = next((c for c in candidatos if c["identificacion"] == id_candidato), None)
        if candidatos:
            candidatos.remove(candidatos)
            print(f"Candidato con ID {id_candidato} eliminado.")
        else:
            print("Candidato no encontrado.")

    # Salir
    elif opcion == "9":
        print("Saliendo del sistema. ¡Hasta luego!")
        break

    else:
        print("Opción no válida. Intenta de nuevo.")