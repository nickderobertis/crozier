

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .delete_client_response_msg import DeleteClientResponseMsg
from .delete_client_response_status import DeleteClientResponseStatus


class DeleteClientResponse(UniversalBaseModel):
    status: typing.Optional[DeleteClientResponseStatus] = None
    msg: typing.Optional[DeleteClientResponseMsg] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
