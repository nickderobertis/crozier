

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CapturePayload(UniversalBaseModel):
    """
    A screenshot of the page, ready to become an image content block.

    `media_type` and `data` arrive separately rather than as a `data:` URL: the
    browser splits them so nothing here has to parse a URL, and so this can be
    handed to the model as an image rather than accidentally as text. Forwarding
    base64 as text shows the model a wall of characters, answers confidently from
    nothing, and bills for every token of it.
    """

    id: typing.Optional[str] = None
    label: typing.Optional[str] = None
    media_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="mediaType"), pydantic.Field(alias="mediaType")
    ] = None
    data: typing.Optional[str] = None
    width: typing.Optional[int] = None
    height: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
