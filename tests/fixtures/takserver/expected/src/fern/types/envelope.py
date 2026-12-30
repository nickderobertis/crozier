

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Envelope(UniversalBaseModel):
    diameter: typing.Optional[float] = None
    null: typing.Optional[bool] = None
    min_x: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minX"), pydantic.Field(alias="minX")
    ] = None
    min_y: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="minY"), pydantic.Field(alias="minY")
    ] = None
    area: typing.Optional[float] = None
    width: typing.Optional[float] = None
    height: typing.Optional[float] = None
    max_x: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxX"), pydantic.Field(alias="maxX")
    ] = None
    max_y: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="maxY"), pydantic.Field(alias="maxY")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
