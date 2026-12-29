

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .signup_response_kind import SignupResponseKind
from .signup_response_next_step import SignupResponseNextStep


class SignupResponse(UniversalBaseModel):
    message: str
    verification_token: typing.Optional[str] = None
    kind: typing.Optional[SignupResponseKind] = None
    next_step: typing.Optional[SignupResponseNextStep] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
