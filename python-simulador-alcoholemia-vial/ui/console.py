from core import backend, validators

def console_menu():
    """
        Muestrar una interfaz de usuario por consola que permita interactuar con el sistema de login. El
        programa muestrar un menú con las opciones de registrar usuario, iniciar sesión, listar usuarios y salir.
    """

    while True:
        print('\n' + '='*30)
        print(' SIMULADOR DE ALCOHOLEMIA VIAL ')
        print('='*30)
        print('¿Desea ingresar un conductor?')
        print('(s) para continuar.')
        print('(n) para salir.')
        print('-' * 30)

        option = input('Seleccione una opcion: ').lower()

        if option == 's':

            while True:

                enter_driver_id = input('ID del conductor: ')

                valid, result = validators.validate_user_input(enter_driver_id)

                if valid:
                    enter_driver_id = result
                    break

                print(result)

            while True:

                enter_license_plate = input('Placa del coche: ')

                valid, result = validators.validate_user_input(enter_license_plate)

                if valid:
                    enter_license_plate = result
                    break

                print(result)

            while True:

                alcohol_input = input('Nivel de Alcohol: ')

                valid, result = validators.validate_alcohol_level(alcohol_input)

                if valid:
                    enter_alcohol_level = result
                    break

                print(result)

            if enter_alcohol_level.is_integer():
                enter_alcohol_level = int(enter_alcohol_level)

            data = backend.process_driver(
                enter_driver_id,
                enter_license_plate,
                enter_alcohol_level
            )

            backend.inser_data(data)
        elif option == 'n':

            print('Cerrando programa')
            break
        else:
            print('Opcion no valida.')
            
    print("Datos guardados correctamente.")