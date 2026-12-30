

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .log_level_int import LogLevelInt
from .log_message_str import LogMessageStr


class JobLog(UniversalBaseModel):
    job_id: str
    node_id: typing.Optional[str] = None
    log_level: LogLevelInt
    messages: typing.List[LogMessageStr]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
