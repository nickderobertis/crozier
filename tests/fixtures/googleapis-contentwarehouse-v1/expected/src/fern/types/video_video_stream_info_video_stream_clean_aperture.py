

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoVideoStreamInfoVideoStreamCleanAperture(UniversalBaseModel):
    height: typing.Optional[int] = None
    horizontal_offset: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="horizontalOffset"), pydantic.Field(alias="horizontalOffset")
    ] = None
    vertical_offset: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="verticalOffset"), pydantic.Field(alias="verticalOffset")
    ] = None
    width: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
