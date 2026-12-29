

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verification_v1list_response_verify_user_request import VerificationV1ListResponseVerifyUserRequest


class VerificationV1ListResponse(UniversalBaseModel):
    requests: typing.Optional[typing.List[VerificationV1ListResponseVerifyUserRequest]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
