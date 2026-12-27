



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v1characters_character_id_movies_response_item import GetApiV1CharactersCharacterIdMoviesResponseItem
    from .get_api_v1characters_character_id_tvshows_response_item import (
        GetApiV1CharactersCharacterIdTvshowsResponseItem,
    )
    from .get_api_v1characters_movie_movie_id_response_item import GetApiV1CharactersMovieMovieIdResponseItem
    from .get_api_v1characters_response import GetApiV1CharactersResponse
    from .get_api_v1characters_tvshow_tvshow_id_response_item import GetApiV1CharactersTvshowTvshowIdResponseItem
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV1CharactersCharacterIdMoviesResponseItem": ".get_api_v1characters_character_id_movies_response_item",
    "GetApiV1CharactersCharacterIdTvshowsResponseItem": ".get_api_v1characters_character_id_tvshows_response_item",
    "GetApiV1CharactersMovieMovieIdResponseItem": ".get_api_v1characters_movie_movie_id_response_item",
    "GetApiV1CharactersResponse": ".get_api_v1characters_response",
    "GetApiV1CharactersTvshowTvshowIdResponseItem": ".get_api_v1characters_tvshow_tvshow_id_response_item",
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
    "GetApiV1CharactersCharacterIdMoviesResponseItem",
    "GetApiV1CharactersCharacterIdTvshowsResponseItem",
    "GetApiV1CharactersMovieMovieIdResponseItem",
    "GetApiV1CharactersResponse",
    "GetApiV1CharactersTvshowTvshowIdResponseItem",
]
