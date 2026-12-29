



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_leg_stream_request_content import AddLegStreamRequestContent
    from .add_leg_stream_request_direction import AddLegStreamRequestDirection
    from .answer_leg_request_codec import AnswerLegRequestCodec
    from .create_leg_request_codecs_item import CreateLegRequestCodecsItem
    from .create_leg_request_sample_format import CreateLegRequestSampleFormat
    from .create_leg_request_type import CreateLegRequestType
    from .create_leg_request_wire_format import CreateLegRequestWireFormat
    from .delete_leg_request_reason import DeleteLegRequestReason
    from .early_media_leg_request_codec import EarlyMediaLegRequestCodec
_dynamic_imports: typing.Dict[str, str] = {
    "AddLegStreamRequestContent": ".add_leg_stream_request_content",
    "AddLegStreamRequestDirection": ".add_leg_stream_request_direction",
    "AnswerLegRequestCodec": ".answer_leg_request_codec",
    "CreateLegRequestCodecsItem": ".create_leg_request_codecs_item",
    "CreateLegRequestSampleFormat": ".create_leg_request_sample_format",
    "CreateLegRequestType": ".create_leg_request_type",
    "CreateLegRequestWireFormat": ".create_leg_request_wire_format",
    "DeleteLegRequestReason": ".delete_leg_request_reason",
    "EarlyMediaLegRequestCodec": ".early_media_leg_request_codec",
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
    "AddLegStreamRequestContent",
    "AddLegStreamRequestDirection",
    "AnswerLegRequestCodec",
    "CreateLegRequestCodecsItem",
    "CreateLegRequestSampleFormat",
    "CreateLegRequestType",
    "CreateLegRequestWireFormat",
    "DeleteLegRequestReason",
    "EarlyMediaLegRequestCodec",
]
