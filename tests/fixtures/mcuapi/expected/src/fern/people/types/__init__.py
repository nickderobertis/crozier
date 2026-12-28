



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v1people_person_id_characters_response_item import GetApiV1PeoplePersonIdCharactersResponseItem
    from .get_api_v1people_person_id_titles_response_item import GetApiV1PeoplePersonIdTitlesResponseItem
    from .get_api_v1people_person_id_titles_response_item_type import GetApiV1PeoplePersonIdTitlesResponseItemType
    from .get_api_v1people_response import GetApiV1PeopleResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV1PeoplePersonIdCharactersResponseItem": ".get_api_v1people_person_id_characters_response_item",
    "GetApiV1PeoplePersonIdTitlesResponseItem": ".get_api_v1people_person_id_titles_response_item",
    "GetApiV1PeoplePersonIdTitlesResponseItemType": ".get_api_v1people_person_id_titles_response_item_type",
    "GetApiV1PeopleResponse": ".get_api_v1people_response",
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
    "GetApiV1PeoplePersonIdCharactersResponseItem",
    "GetApiV1PeoplePersonIdTitlesResponseItem",
    "GetApiV1PeoplePersonIdTitlesResponseItemType",
    "GetApiV1PeopleResponse",
]
