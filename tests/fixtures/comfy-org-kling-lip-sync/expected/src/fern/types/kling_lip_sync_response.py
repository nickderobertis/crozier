

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kling_lip_sync_response_data import KlingLipSyncResponseData


class KlingLipSyncResponse(UniversalBaseModel):
    code: typing.Optional[int] = pydantic.Field(default=None)
    """
    Error code
    """

    data: typing.Optional[KlingLipSyncResponseData] = None
    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Error message
    """

    request_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Request ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
