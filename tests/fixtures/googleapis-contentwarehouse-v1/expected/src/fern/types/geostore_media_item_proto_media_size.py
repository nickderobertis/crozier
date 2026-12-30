

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreMediaItemProtoMediaSize(UniversalBaseModel):
    """
    Width and height of the original photo in pixels.
    """

    original_height_px: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="originalHeightPx"), pydantic.Field(alias="originalHeightPx")
    ] = None
    original_width_px: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="originalWidthPx"), pydantic.Field(alias="originalWidthPx")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
