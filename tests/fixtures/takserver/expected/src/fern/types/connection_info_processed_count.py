

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ConnectionInfoProcessedCount(UniversalBaseModel):
    opaque: typing.Optional[int] = None
    acquire: typing.Optional[int] = None
    release: typing.Optional[int] = None
    and_increment: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="andIncrement"), pydantic.Field(alias="andIncrement")
    ] = None
    and_decrement: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="andDecrement"), pydantic.Field(alias="andDecrement")
    ] = None
    plain: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
