

from typing import Any, Dict, List, Optional, Tuple

import pydantic

from .jsonable_encoder import jsonable_encoder



def traverse_query_dict(dict_flat: Dict[str, Any], key_prefix: Optional[str] = None) -> List[Tuple[str, Any]]:
    result = []
    for k, v in dict_flat.items():
        key = f"{key_prefix}[{k}]" if key_prefix is not None else k
        if isinstance(v, dict):
            result.extend(traverse_query_dict(v, key))
        elif isinstance(v, list):
            for arr_v in v:
                if isinstance(arr_v, dict):
                    result.extend(traverse_query_dict(arr_v, key))
                else:
                    result.append((key, arr_v))
        else:
            result.append((key, v))
    return result


def single_query_encoder(query_key: str, query_value: Any) -> List[Tuple[str, Any]]:
    if isinstance(query_value, pydantic.BaseModel) or isinstance(query_value, dict):
        if isinstance(query_value, pydantic.BaseModel):
            obj_dict = query_value.dict(by_alias=True)
        else:
            obj_dict = query_value
        return traverse_query_dict(obj_dict, query_key)
    elif isinstance(query_value, list):
        encoded_values: List[Tuple[str, Any]] = []
        for value in query_value:
            if isinstance(value, pydantic.BaseModel) or isinstance(value, dict):
                if isinstance(value, pydantic.BaseModel):
                    obj_dict = value.dict(by_alias=True)
                elif isinstance(value, dict):
                    obj_dict = value

                encoded_values.extend(single_query_encoder(query_key, obj_dict))
            else:
                encoded_values.append((query_key, value))

        return encoded_values

    return [(query_key, query_value)]


def encode_query(query: Optional[Dict[str, Any]]) -> Optional[List[Tuple[str, Any]]]:
    if query is None:
        return None

    encoded_query = []
    for k, v in query.items():
        encoded_query.extend(single_query_encoder(k, v))
    return encoded_query


def form_object_query(key: str, value: Any, explode: bool = True) -> Dict[str, Any]:
    """The query entries of an object parameter in the `form` style, which a
    query parameter takes unless it declares another: with `explode`, each
    property is its own parameter (`latitude=1.1&longitude=2.2`); without, one
    parameter holds each property's name and value, joined by commas
    (`filter=name,ada,age,36`). The parameter's own `key` is cleared, so these
    entries replace it; a value that is not an object leaves it as it is."""
    encoded = jsonable_encoder(value)
    if not isinstance(encoded, dict):
        return {}
    properties = {name: item for name, item in encoded.items() if item is not None}
    if explode:
        return {key: None, **properties}
    return {key: ",".join(f"{name},{_form_text(item)}" for name, item in properties.items())}


def _form_text(value: Any) -> str:
    """A property value's text in a joined `form` parameter."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value)
