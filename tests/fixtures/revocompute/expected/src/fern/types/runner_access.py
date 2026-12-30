

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .runner_access_request_status import RunnerAccessRequestStatus


class RunnerAccess(UniversalBaseModel):
    restricted: bool
    policy_id: typing.Optional[str] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    requestable: typing.Optional[bool] = None
    granted: typing.Optional[bool] = None
    request_status: typing.Optional[RunnerAccessRequestStatus] = None
    expired: typing.Optional[bool] = None
    expires_at: typing.Optional[float] = None
    notice: typing.Optional[typing.Dict[str, typing.Any]] = None
    license: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
