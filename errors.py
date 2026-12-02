class ReglaNegocioError(Exception):
    pass


class NoEncontradoError(Exception):
    pass


def exigir(condicion, mensaje):
    if not condicion:
        raise ReglaNegocioError(mensaje)
