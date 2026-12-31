

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsUserCreateRequest(UniversalBaseModel):
    name: str
    expires_in: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="expiresIn"), pydantic.Field(alias="expiresIn")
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
