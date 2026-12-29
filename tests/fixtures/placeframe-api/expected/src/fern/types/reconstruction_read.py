

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .reconstruction_status import ReconstructionStatus


class ReconstructionRead(UniversalBaseModel):
    capture_session_id: str
    id: str
    created_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    updated_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    status: ReconstructionStatus
    manifest_version: int
    manifest: typing.Dict[str, typing.Any]
    progress_current: typing.Optional[int] = None
    progress_total: typing.Optional[int] = None
    progress_attempt: typing.Optional[int] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
