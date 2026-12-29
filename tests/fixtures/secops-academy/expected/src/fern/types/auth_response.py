

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .user_summary import UserSummary


class AuthResponse(UniversalBaseModel):
    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Token JWT para autenticar solicitudes posteriores.
    """

    user: typing.Optional[UserSummary] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
