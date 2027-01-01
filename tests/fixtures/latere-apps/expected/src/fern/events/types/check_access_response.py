

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CheckAccessResponse(UniversalBaseModel):
    admit: bool
    reason: typing.Optional[str] = pydantic.Field(default=None)
    """
    Why the request was refused: `session`, `app_not_found`, `host_mismatch` or the authorizer's reason for a session; `pass_unavailable`, `pass_invalid`, `app_not_found`, `host_mismatch` or `access_refused` for a capture pass.
    """

    ttl: int = pydantic.Field()
    """
    Seconds the edge may keep an admission; 0 with a refusal.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
