

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_action_daemon_request_config import AddActionDaemonRequestConfig
from .add_action_daemon_request_type import AddActionDaemonRequestType


class AddActionDaemonRequest(UniversalBaseModel):
    name: str
    type: AddActionDaemonRequestType
    config: AddActionDaemonRequestConfig

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
