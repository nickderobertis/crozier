

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auth_mfa_unenroll_response_data import AuthMfaUnenrollResponseData


class AuthMfaUnenrollResponse(UniversalBaseModel):
    message: str
    data: AuthMfaUnenrollResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
