

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TikOverrides(UniversalBaseModel):
    asian: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Asian"), pydantic.Field(alias="Asian")
    ] = None
    disc_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="DiscType"), pydantic.Field(alias="DiscType")
    ] = None
    foreign: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Foreign"), pydantic.Field(alias="Foreign")
    ] = None
    opera: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="Opera"), pydantic.Field(alias="Opera")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
