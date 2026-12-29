

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .service_dto_service_endpoint import ServiceDtoServiceEndpoint


class ServiceDto(UniversalBaseModel):
    id: str
    type: str
    service_endpoint: typing_extensions.Annotated[
        ServiceDtoServiceEndpoint, FieldMetadata(alias="serviceEndpoint"), pydantic.Field(alias="serviceEndpoint")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
