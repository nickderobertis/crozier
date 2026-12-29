

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .thread_status import ThreadStatus


class ActiveRunRecord(UniversalBaseModel):
    """
    Minimal durable run identity used to recover a viewing binding.
    """

    run_id: str
    status: ThreadStatus
    feature_tag: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
