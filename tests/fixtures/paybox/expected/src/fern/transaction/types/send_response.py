

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .send_response_signature import SendResponseSignature
from .send_response_status import SendResponseStatus


class SendResponse(UniversalBaseModel):
    status: typing.Optional[SendResponseStatus] = None
    signature: typing.Optional[SendResponseSignature] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
