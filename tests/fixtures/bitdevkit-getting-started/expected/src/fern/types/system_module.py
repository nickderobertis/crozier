

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SystemModule(UniversalBaseModel):
    name: typing.Optional[str] = None
    enabled: typing.Optional[bool] = None
    is_registered: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isRegistered"), pydantic.Field(alias="isRegistered")
    ] = None
    priority: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
