

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verification_v1answer import VerificationV1Answer


class VerificationV1ListResponseVerifyUserRequest(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing.Optional[str] = None
    user_name: typing.Optional[str] = None
    user_game_name: typing.Optional[str] = None
    contacts: typing.Optional[str] = None
    answers: typing.Optional[typing.List[VerificationV1Answer]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
