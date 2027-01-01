

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .authorization_status_details import AuthorizationStatusDetails
from .authorization_status_status import AuthorizationStatusStatus


class AuthorizationStatus(UniversalBaseModel):
    """
    The status fields for an authorized payment.
    """

    status: typing.Optional[AuthorizationStatusStatus] = pydantic.Field(default=None)
    """
    The status for the authorized payment.
    """

    status_details: typing.Optional[AuthorizationStatusDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
