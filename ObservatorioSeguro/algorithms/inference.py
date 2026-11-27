"""Punto 5. Inferencia mediante encadenamiento hacia adelante."""
from models.logic import match_premises, substitute


def forward_chain(kb):
    """Retorna una tupla con los hechos originales y derivados, sin duplicados.

    Cada ronda usa los hechos disponibles al comenzarla. La base de entrada
    debe conservarse.
    kb.facts contiene objetos Atom; kb.rules contiene objetos Rule con los
    atributos premises y conclusion. Los hechos se comparan directamente.

    Tips:
    - match_premises(regla.premises, hechos) genera (sustitución, hechos usados).
      Si no hay coincidencias, no genera resultados. La sustitución es un
      diccionario, por ejemplo {'?p': 'ana'}.
    - substitute(regla.conclusion, sustitución) retorna un nuevo objeto Atom
      con las variables reemplazadas por los valores de la sustitución.
    """
    hechos = []
    for hecho in kb.facts:
        if hecho not in hechos:
            hechos.append(hecho)

    while True:
        hechosIteracion = tuple(hechos)
        nuevos = []

        for rule in kb.rules:
            for sustituto, hechosUsados in match_premises(rule.premises, hechosIteracion):
                conclusion = substitute(rule.conclusion, sustituto)
                if (conclusion not in hechos) and (conclusion not in nuevos):
                    nuevos.append(conclusion)

        if not nuevos:
            break

        hechos.extend(nuevos)

    return tuple(hechos)