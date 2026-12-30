



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .crate import Crate
    from .ladder import Ladder
    from .ledger import Ledger
    from .orchard import Orchard
    from .press import Press
    from .season import Season
    from .tool import Tool, Tool_Ladder, Tool_Press
    from .varieties import Varieties
    from .yield_ import Yield
_dynamic_imports: typing.Dict[str, str] = {
    "Crate": ".crate",
    "Ladder": ".ladder",
    "Ledger": ".ledger",
    "Orchard": ".orchard",
    "Press": ".press",
    "Season": ".season",
    "Tool": ".tool",
    "Tool_Ladder": ".tool",
    "Tool_Press": ".tool",
    "Varieties": ".varieties",
    "Yield": ".yield_",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Crate",
    "Ladder",
    "Ledger",
    "Orchard",
    "Press",
    "Season",
    "Tool",
    "Tool_Ladder",
    "Tool_Press",
    "Varieties",
    "Yield",
]
