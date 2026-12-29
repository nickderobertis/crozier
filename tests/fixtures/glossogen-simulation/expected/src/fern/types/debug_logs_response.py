

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .debug_log_entry import DebugLogEntry


class DebugLogsResponse(UniversalBaseModel):
    """
    Response containing debug log entries for a simulation run.
    """

    entries: typing.List[DebugLogEntry]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
