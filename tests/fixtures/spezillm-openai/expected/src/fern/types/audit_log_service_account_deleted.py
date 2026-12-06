

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogServiceAccountDeleted(UniversalBaseModel):
    """
    The details for events with this `type`.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The service account ID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
