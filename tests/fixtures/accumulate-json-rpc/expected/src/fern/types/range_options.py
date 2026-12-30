

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RangeOptions(UniversalBaseModel):
    start: typing.Optional[int] = None
    count: typing.Optional[int] = None
    expand: typing.Optional[bool] = None
    from_end: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="fromEnd"), pydantic.Field(alias="fromEnd")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
