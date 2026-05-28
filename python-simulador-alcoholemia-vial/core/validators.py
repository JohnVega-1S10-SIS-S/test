def validate_alcohol_level(value):

    try:
        value = float(value)

        if value < 0:
            return False, 'El nivel no puede ser negativo.'

        return True, value

    except ValueError:
        return False, 'Ingrese un número válido.'
    
def validate_user_input(value):

    # Comprehensive empty input check
    if value.strip() == "":
        return False, 'Error: Input cannot be empty'
    
    return True, value