

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RegisterResponse(UniversalBaseModel):
    """
    Registration response — tokens if no verification needed.
    """

    access_token: typing.Optional[str] = None
    refresh_token: typing.Optional[str] = None
    requires_verification: typing.Optional[bool] = None
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
