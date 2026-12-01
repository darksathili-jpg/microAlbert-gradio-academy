"""Corrections testables pour les contrats du lot C."""


def tours(historique):
    """
    >>> tours([{"role": "user"}, {"role": "assistant"}])
    1
    """
    return len(historique) // 2


def progression(mots):
    """
    >>> list(progression(["a", "b"]))
    [('a', 50), ('a b', 100)]
    >>> list(progression([]))
    []
    """
    for index in range(1, len(mots) + 1):
        yield " ".join(mots[:index]), 100 * index // len(mots)


def niveau_restant(niveau, total):
    """
    >>> niveau_restant(2, 3)
    1
    >>> niveau_restant(4, 3)
    0
    """
    return max(0, total - niveau)
