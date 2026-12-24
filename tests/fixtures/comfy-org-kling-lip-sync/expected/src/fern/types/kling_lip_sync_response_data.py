

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .kling_lip_sync_response_data_task_info import KlingLipSyncResponseDataTaskInfo
from .kling_lip_sync_response_data_task_result import KlingLipSyncResponseDataTaskResult
from .kling_task_status import KlingTaskStatus


class KlingLipSyncResponseData(UniversalBaseModel):
    created_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Task creation time
    """

    task_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Task ID
    """

    task_info: typing.Optional[KlingLipSyncResponseDataTaskInfo] = None
    task_result: typing.Optional[KlingLipSyncResponseDataTaskResult] = None
    task_status: typing.Optional[KlingTaskStatus] = None
    updated_at: typing.Optional[int] = pydantic.Field(default=None)
    """
    Task update time
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
