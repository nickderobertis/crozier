

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CleanupJobItem(UniversalBaseModel):
    attempt: int
    completed_at: typing.Optional[str] = None
    discarded_at: typing.Optional[str] = None
    id: int
    max_attempts: int
    scheduled_at: typing.Optional[str] = None
    state: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
