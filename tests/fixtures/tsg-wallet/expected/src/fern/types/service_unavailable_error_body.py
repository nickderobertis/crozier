

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .service_unavailable_error_body_details_value import ServiceUnavailableErrorBodyDetailsValue
from .service_unavailable_error_body_error_value import ServiceUnavailableErrorBodyErrorValue
from .service_unavailable_error_body_info_value import ServiceUnavailableErrorBodyInfoValue


class ServiceUnavailableErrorBody(UniversalBaseModel):
    status: typing.Optional[str] = None
    info: typing.Optional[typing.Dict[str, typing.Optional[ServiceUnavailableErrorBodyInfoValue]]] = None
    error: typing.Optional[typing.Dict[str, typing.Optional[ServiceUnavailableErrorBodyErrorValue]]] = None
    details: typing.Optional[typing.Dict[str, ServiceUnavailableErrorBodyDetailsValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
