

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AuditLogActorServiceAccount(UniversalBaseModel):
    """
    The service account that performed the audit logged action.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The service account id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
