

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogLogoutFailed(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    error_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    The error code of the failure.
    """

    error_message: typing.Optional[str] = pydantic.Field(default=None)
    """
    The error message of the failure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
