

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_system_microservices_list_response_microservices_item import (
    GetSystemMicroservicesListResponseMicroservicesItem,
)


class GetSystemMicroservicesListResponse(UniversalBaseModel):
    microservices: typing.Optional[typing.List[GetSystemMicroservicesListResponseMicroservicesItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
