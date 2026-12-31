

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HookdeckCredentialsUpdate(UniversalBaseModel):
    """
    Partial Hookdeck credentials for PATCH updates (RFC 7396 merge-patch).
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Hookdeck authentication token.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
