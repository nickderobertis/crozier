

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .application_template_create_request_application_microservices_item import (
    ApplicationTemplateCreateRequestApplicationMicroservicesItem,
)
from .nats_config_object import NatsConfigObject


class ApplicationTemplateCreateRequestApplication(UniversalBaseModel):
    microservices: typing.Optional[typing.List[ApplicationTemplateCreateRequestApplicationMicroservicesItem]] = None
    nats_config: typing_extensions.Annotated[
        typing.Optional[NatsConfigObject], FieldMetadata(alias="natsConfig"), pydantic.Field(alias="natsConfig")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
