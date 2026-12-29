

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_archive_response_api_version import RunArchiveResponseApiVersion
from .thread_status import ThreadStatus


class RunArchiveResponse(UniversalBaseModel):
    """
    Acknowledge a run moved to the archived state.
    """

    api_version: typing.Optional[RunArchiveResponseApiVersion] = None
    run_id: str
    status: typing.Optional[ThreadStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
