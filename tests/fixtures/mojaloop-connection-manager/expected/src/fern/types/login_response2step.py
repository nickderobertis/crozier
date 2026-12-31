

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .login_response2step_token import LoginResponse2StepToken


class LoginResponse2Step(UniversalBaseModel):
    """
    login2step response
    """

    ok: typing.Optional[bool] = None
    token: typing.Optional[LoginResponse2StepToken] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
