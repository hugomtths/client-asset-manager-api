class DuplicatedError(Exception):
    """Lançada quando um recurso já existe e viola uma regra de unicidade."""
    pass

class NotFoundError(Exception):
    """Lançada quando um recurso não é encontrado."""
    pass