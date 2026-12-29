

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .users_verify_totp_response_code_type import UsersVerifyTotpResponseCodeType


class UsersVerifyTotpResponse(UniversalBaseModel):
    verified: typing.Optional[bool] = None
    code_type: typing.Optional[UsersVerifyTotpResponseCodeType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
