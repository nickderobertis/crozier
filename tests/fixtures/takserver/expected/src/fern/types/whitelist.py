

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Whitelist(UniversalBaseModel):
    groups: typing.Optional[typing.List[str]] = None
    domain: typing.Optional[str] = None
    token: typing.Optional[str] = None
    private_group: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="privateGroup"), pydantic.Field(alias="privateGroup")
    ] = None
    group: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
