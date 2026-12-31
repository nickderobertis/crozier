

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_microservices_response import GetMicroservicesResponse
from .nats_config_object import NatsConfigObject


class ApplicationGetResponse(UniversalBaseModel):
    id: typing.Optional[float] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    is_activated: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isActivated"), pydantic.Field(alias="isActivated")
    ] = None
    nats_config: typing_extensions.Annotated[
        typing.Optional[NatsConfigObject], FieldMetadata(alias="natsConfig"), pydantic.Field(alias="natsConfig")
    ] = None
    microservices: typing.Optional[typing.List[GetMicroservicesResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
