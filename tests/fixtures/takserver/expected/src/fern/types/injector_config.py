

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class InjectorConfig(UniversalBaseModel):
    uid: typing.Optional[str] = None
    to_inject: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="toInject"), pydantic.Field(alias="toInject")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
