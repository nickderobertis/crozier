

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NumberFilterNullable(UniversalBaseModel):
    eq: typing.Optional[float] = None
    gt: typing.Optional[float] = None
    gte: typing.Optional[float] = None
    in_: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="in"), pydantic.Field(alias="in")
    ] = None
    lt: typing.Optional[float] = None
    lte: typing.Optional[float] = None
    ne: typing.Optional[float] = None
    not_in: typing_extensions.Annotated[
        typing.Optional[typing.List[float]], FieldMetadata(alias="notIn"), pydantic.Field(alias="notIn")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
