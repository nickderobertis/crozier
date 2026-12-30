

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sessions_create_session_token_from_template_response_object import (
    SessionsCreateSessionTokenFromTemplateResponseObject,
)


class SessionsCreateSessionTokenFromTemplateResponse(UniversalBaseModel):
    object: typing.Optional[SessionsCreateSessionTokenFromTemplateResponseObject] = None
    jwt: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
