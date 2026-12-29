

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_customer_response_status import GetCustomerResponseStatus


class GetCustomerResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    status: GetCustomerResponseStatus
    fields: typing.Optional[typing.Dict[str, typing.Any]] = None
    provided_fields: typing.Optional[typing.Dict[str, typing.Any]] = None
    message: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
