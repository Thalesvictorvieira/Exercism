EXPECTED_BAKE_TIME = 40

def bake_time_remaining(elapsed_bake_time):
    """
    recebe  o tempo de cozimento que a lasanha está no forno, se o tempo que a lasanha está no forno for menor que o tempo fixo necessario, retorna quanto tempo falta
    """
    if elapsed_bake_time < EXPECTED_BAKE_TIME:
        falta = EXPECTED_BAKE_TIME - elapsed_bake_time
        return falta
    return "A lasanha ja passou do tempo de cozimento"

def preparation_time_in_minutes(number_of_layers):
    """
    Calcula o tempo necessarrio para o cozimento da lasanha baseando-se em quantas camadas a lanha tem
    """
    coking_layes_time = number_of_layers * 2
    return coking_layes_time


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """
    Calcula o tempo necessario para o cozimento da lasanha baseando-se na quantidade de camadas, 
    e calcula quanto tempo falta pela quantitade de tempo que ja ficou no forno 
    """
    coking_layes_time = number_of_layers * 2


    return elapsed_bake_time + coking_layes_time
