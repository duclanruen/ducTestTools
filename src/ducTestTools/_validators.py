from numbers import Real
from functools import wraps
import inspect

def validate_positive(*param_names: str):
    """
    Décorateur: vérifie que les paramètres donnés sont des nombres (int/float)
    et strictement positifs (> 0). Refuse aussi les bool et les textes.
    """
    def decorator(func):
        sig = inspect.signature(func)

        @wraps(func)
        def wrapper(*args, **kwargs):
            bound = sig.bind(*args, **kwargs)
            bound.apply_defaults()

            for name in param_names:
                if name not in bound.arguments:
                    raise TypeError(f"Paramètre '{name}' introuvable pour {func.__name__}()")

                value = bound.arguments[name]

                if isinstance(value, bool) or not isinstance(value, Real):
                    raise TypeError(
                        f"{func.__name__}(): '{name}' doit être un nombre (int/float), reçu: {type(value).__name__}"
                    )

                if value <= 0:
                    raise ValueError(
                        f"{func.__name__}(): '{name}' doit être > 0, reçu: {value}"
                    )

            return func(*args, **kwargs)

        return wrapper
    return decorator
