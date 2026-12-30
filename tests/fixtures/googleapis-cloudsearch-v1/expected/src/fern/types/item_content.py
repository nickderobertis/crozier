

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .item_content_content_format import ItemContentContentFormat
from .upload_item_ref import UploadItemRef


class ItemContent(UniversalBaseModel):
    """
    Content of an item to be indexed and surfaced by Cloud Search. Only UTF-8 encoded strings are allowed as inlineContent. If the content is uploaded and not binary, it must be UTF-8 encoded.
    """

    content_data_ref: typing_extensions.Annotated[
        typing.Optional[UploadItemRef],
        FieldMetadata(alias="contentDataRef"),
        pydantic.Field(
            alias="contentDataRef", description="Upload reference ID of a previously uploaded content via write method."
        ),
    ] = None
    """
    Upload reference ID of a previously uploaded content via write method.
    """

    content_format: typing_extensions.Annotated[
        typing.Optional[ItemContentContentFormat],
        FieldMetadata(alias="contentFormat"),
        pydantic.Field(alias="contentFormat"),
    ] = None
    hash: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hashing info calculated and provided by the API client for content. Can be used with the items.push method to calculate modified state. The maximum length is 2048 characters.
    """

    inline_content: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inlineContent"),
        pydantic.Field(
            alias="inlineContent",
            description="Content that is supplied inlined within the update method. The maximum length is 102400 bytes (100 KiB).",
        ),
    ] = None
    """
    Content that is supplied inlined within the update method. The maximum length is 102400 bytes (100 KiB).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
