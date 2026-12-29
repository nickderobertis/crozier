

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .verification_v1reject_request_reject_reason import VerificationV1RejectRequestRejectReason


class VerificationV1RejectRequest(UniversalBaseModel):
    user_id: typing.Optional[str] = None
    rejection_reason: typing.Optional[VerificationV1RejectRequestRejectReason] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
