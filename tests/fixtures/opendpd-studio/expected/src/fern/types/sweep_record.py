

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sweep_cell import SweepCell
from .sweep_preview import SweepPreview
from .sweep_record_status import SweepRecordStatus


class SweepRecord(UniversalBaseModel):
    cells: typing.List[SweepCell]
    created_at: typing.Optional[dt.datetime] = None
    elapsed_seconds: typing.Optional[float] = None
    preview: SweepPreview
    reason: typing.Optional[str] = None
    started_at: typing.Optional[dt.datetime] = None
    status: typing.Optional[SweepRecordStatus] = None
    sweep_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
