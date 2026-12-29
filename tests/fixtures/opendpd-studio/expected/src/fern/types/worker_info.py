

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class WorkerInfo(UniversalBaseModel):
    """
    Identity of the worker process. PID alone is never trusted: the
    process creation time must match too (PIDs are recycled).
    """

    create_time: float
    host: str
    pid: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
