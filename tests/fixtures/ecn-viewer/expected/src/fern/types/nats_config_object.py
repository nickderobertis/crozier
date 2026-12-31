

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsConfigObject(UniversalBaseModel):
    nats_access: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="natsAccess"), pydantic.Field(alias="natsAccess")
    ] = None
    nats_rule: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="natsRule"), pydantic.Field(alias="natsRule")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
