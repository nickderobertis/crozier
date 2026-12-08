



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .image_block import ImageBlock
    from .image_block_type import ImageBlockType
    from .message import Message
    from .message_attachment import MessageAttachment, MessageAttachment_Image, MessageAttachment_Text
    from .message_content import MessageContent
    from .message_content_one_item import MessageContentOneItem, MessageContentOneItem_Image, MessageContentOneItem_Text
    from .text_block import TextBlock
_dynamic_imports: typing.Dict[str, str] = {
    "ImageBlock": ".image_block",
    "ImageBlockType": ".image_block_type",
    "Message": ".message",
    "MessageAttachment": ".message_attachment",
    "MessageAttachment_Image": ".message_attachment",
    "MessageAttachment_Text": ".message_attachment",
    "MessageContent": ".message_content",
    "MessageContentOneItem": ".message_content_one_item",
    "MessageContentOneItem_Image": ".message_content_one_item",
    "MessageContentOneItem_Text": ".message_content_one_item",
    "TextBlock": ".text_block",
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
    "ImageBlock",
    "ImageBlockType",
    "Message",
    "MessageAttachment",
    "MessageAttachment_Image",
    "MessageAttachment_Text",
    "MessageContent",
    "MessageContentOneItem",
    "MessageContentOneItem_Image",
    "MessageContentOneItem_Text",
    "TextBlock",
]
