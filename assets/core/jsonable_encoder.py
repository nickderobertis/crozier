

"""
jsonable_encoder converts a Python object to a JSON-friendly dict
(e.g. datetimes to strings, Pydantic models to dicts).

Taken from FastAPI, and made a bit simpler
https://github.com/tiangolo/fastapi/blob/master/fastapi/encoders.py
"""


























import base64
import dataclasses
import datetime as dt
from enum import Enum
from pathlib import PurePath
from types import GeneratorType
from typing import Any, Callable, Dict, List, Optional, Set, Union
from urllib.parse import quote, unquote

import pydantic
from .datetime_utils import serialize_datetime
from .pydantic_utilities import (
    IS_PYDANTIC_V2,
    encode_by_type,
    to_jsonable_with_fallback,
)

SetIntStr = Set[Union[int, str]]
DictIntStrAny = Dict[Union[int, str], Any]


def jsonable_encoder(obj: Any, custom_encoder: Optional[Dict[Any, Callable[[Any], Any]]] = None) -> Any:
    custom_encoder = custom_encoder or {}


    if obj is Ellipsis:
        return None
    if custom_encoder:
        if type(obj) in custom_encoder:
            return custom_encoder[type(obj)](obj)
        else:
            for encoder_type, encoder_instance in custom_encoder.items():
                if isinstance(obj, encoder_type):
                    return encoder_instance(obj)
    if isinstance(obj, pydantic.BaseModel):
        if IS_PYDANTIC_V2:
            encoder = getattr(obj.model_config, "json_encoders", {})  # type: ignore # Pydantic v2
        else:
            encoder = getattr(obj.__config__, "json_encoders", {})  # type: ignore # Pydantic v1
        if custom_encoder:
            encoder.update(custom_encoder)
        obj_dict = obj.dict(by_alias=True)
        if "__root__" in obj_dict:
            obj_dict = obj_dict["__root__"]
        return jsonable_encoder(obj_dict, custom_encoder=encoder)
    if dataclasses.is_dataclass(obj):
        obj_dict = dataclasses.asdict(obj)  # type: ignore
        return jsonable_encoder(obj_dict, custom_encoder=custom_encoder)
    if isinstance(obj, bytes):
        return base64.b64encode(obj).decode("utf-8")
    if isinstance(obj, Enum):
        return obj.value
    if isinstance(obj, PurePath):
        return str(obj)
    if isinstance(obj, (str, int, float, type(None))):
        return obj
    if isinstance(obj, dt.datetime):
        return serialize_datetime(obj)
    if isinstance(obj, dt.date):
        return str(obj)
    if isinstance(obj, dict):
        encoded_dict = {}
        allowed_keys = set(obj.keys())
        for key, value in obj.items():
            if key in allowed_keys:
                if value is Ellipsis:
                    continue
                encoded_key = jsonable_encoder(key, custom_encoder=custom_encoder)
                encoded_value = jsonable_encoder(value, custom_encoder=custom_encoder)
                encoded_dict[encoded_key] = encoded_value
        return encoded_dict
    if isinstance(obj, (list, set, frozenset, GeneratorType, tuple)):
        encoded_list = []
        for item in obj:
            if item is Ellipsis:
                continue
            encoded_list.append(jsonable_encoder(item, custom_encoder=custom_encoder))
        return encoded_list

    def fallback_serializer(o: Any) -> Any:
        attempt_encode = encode_by_type(o)
        if attempt_encode is not None:
            return attempt_encode

        try:
            data = dict(o)
        except Exception as e:
            errors: List[Exception] = []
            errors.append(e)
            try:
                data = vars(o)
            except Exception as e:
                errors.append(e)
                raise ValueError(errors) from e
        return jsonable_encoder(data, custom_encoder=custom_encoder)

    return to_jsonable_with_fallback(obj, fallback_serializer)


def _simple_style_pairs(obj: Any, explode: bool) -> Optional[str]:
    """An object path parameter as OpenAPI's `simple` style writes it: each
    property's name and value joined by commas (`role,admin,level,5`), or, with
    `explode`, each as `name=value` (`role=admin,level=5`), a property holding
    None left out and a boolean as `true`/`false`; None where `obj` is no object
    or holds no property, whose empty segment would leave the path's route."""
    if not isinstance(obj, (dict, pydantic.BaseModel)):
        return None
    encoded = jsonable_encoder(obj)
    if not isinstance(encoded, dict):
        return None
    pairs = [
        (str(name), ("true" if value else "false") if isinstance(value, bool) else str(value))
        for name, value in encoded.items()
        if value is not None
    ]
    if not pairs:
        return None
    return ",".join(f"{name}={value}" if explode else f"{name},{value}" for name, value in pairs)


def encode_path_param(obj: Any, explode: bool = False) -> str:
    """Encode a value for use in a URL path segment.

    Ensures proper string conversion for all types, including
    booleans which need lowercase 'true'/'false' rather than
    Python's 'True'/'False'.
    """
    pairs = _simple_style_pairs(obj, explode)
    if pairs is not None:
        return pairs
    if isinstance(obj, bool):
        return "true" if obj else "false"
    items = _simple_style_items(obj)
    value = ",".join(items) if items is not None else str(jsonable_encoder(obj))

    for segment in unquote(value).split("/"):
        _reject_dot_segment(segment)
    return value


def quote_path_param(obj: Any) -> str:
    """Encode a value for use in a URL path segment, percent-encoding it.

    Same as encode_path_param, except the result is percent-encoded so
    that a value containing "/" or ".." cannot change which endpoint
    the request resolves to.
    """
    if isinstance(obj, bool):
        return "true" if obj else "false"
    items = _simple_style_items(obj)
    if items is not None:
        for item in items:
            _reject_dot_segment(item)
        return ",".join(quote(item, safe="") for item in items)
    value = str(jsonable_encoder(obj))
    _reject_dot_segment(value)
    return quote(value, safe="")


def _simple_style_items(obj: Any) -> Optional[List[str]]:
    """A list path parameter's items as OpenAPI's default `simple` style writes
    them, to be joined by commas (a boolean as `true`/`false`), or None where
    `obj` is not a list."""
    if not isinstance(obj, (list, tuple, set, frozenset)):
        return None
    return [
        ("true" if item else "false") if isinstance(item, bool) else str(item)
        for item in jsonable_encoder(list(obj))
    ]


def _reject_dot_segment(value: str) -> None:

    if value in (".", ".."):
        raise ValueError(f'Invalid path parameter value "{value}": "." and ".." are not allowed.')
