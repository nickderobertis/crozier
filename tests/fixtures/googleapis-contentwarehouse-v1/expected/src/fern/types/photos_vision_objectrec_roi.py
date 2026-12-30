

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosVisionObjectrecRoi(UniversalBaseModel):
    """
    A region of interest in the image.
    """

    x_max: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="xMax"), pydantic.Field(alias="xMax")
    ] = None
    x_min: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="xMin"), pydantic.Field(alias="xMin")
    ] = None
    y_max: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="yMax"), pydantic.Field(alias="yMax")
    ] = None
    y_min: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="yMin"), pydantic.Field(alias="yMin")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
