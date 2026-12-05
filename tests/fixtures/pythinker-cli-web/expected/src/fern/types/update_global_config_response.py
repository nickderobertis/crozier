

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .global_config import GlobalConfig


class UpdateGlobalConfigResponse(UniversalBaseModel):
    """
    Response after updating global config.
    """

    config: GlobalConfig = pydantic.Field()
    """
    Updated config snapshot
    """

    restarted_session_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    IDs of restarted sessions
    """

    skipped_busy_session_ids: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    IDs of busy sessions that were skipped
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
