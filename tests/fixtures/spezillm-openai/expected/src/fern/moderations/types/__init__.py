



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_moderation_request_input import CreateModerationRequestInput
    from .create_moderation_request_input_two_item import (
        CreateModerationRequestInputTwoItem,
        CreateModerationRequestInputTwoItem_ImageUrl,
        CreateModerationRequestInputTwoItem_Text,
    )
    from .create_moderation_request_input_two_item_image_url import CreateModerationRequestInputTwoItemImageUrl
    from .create_moderation_request_input_two_item_image_url_image_url import (
        CreateModerationRequestInputTwoItemImageUrlImageUrl,
    )
    from .create_moderation_request_input_two_item_text import CreateModerationRequestInputTwoItemText
    from .create_moderation_request_model import CreateModerationRequestModel
    from .create_moderation_request_model_one import CreateModerationRequestModelOne
_dynamic_imports: typing.Dict[str, str] = {
    "CreateModerationRequestInput": ".create_moderation_request_input",
    "CreateModerationRequestInputTwoItem": ".create_moderation_request_input_two_item",
    "CreateModerationRequestInputTwoItemImageUrl": ".create_moderation_request_input_two_item_image_url",
    "CreateModerationRequestInputTwoItemImageUrlImageUrl": ".create_moderation_request_input_two_item_image_url_image_url",
    "CreateModerationRequestInputTwoItemText": ".create_moderation_request_input_two_item_text",
    "CreateModerationRequestInputTwoItem_ImageUrl": ".create_moderation_request_input_two_item",
    "CreateModerationRequestInputTwoItem_Text": ".create_moderation_request_input_two_item",
    "CreateModerationRequestModel": ".create_moderation_request_model",
    "CreateModerationRequestModelOne": ".create_moderation_request_model_one",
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
    "CreateModerationRequestInput",
    "CreateModerationRequestInputTwoItem",
    "CreateModerationRequestInputTwoItemImageUrl",
    "CreateModerationRequestInputTwoItemImageUrlImageUrl",
    "CreateModerationRequestInputTwoItemText",
    "CreateModerationRequestInputTwoItem_ImageUrl",
    "CreateModerationRequestInputTwoItem_Text",
    "CreateModerationRequestModel",
    "CreateModerationRequestModelOne",
]
