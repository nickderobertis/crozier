

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .context_operation import ContextOperation
from .point_status_response_status import PointStatusResponseStatus


class PointStatusResponse(UniversalBaseModel):
    active_operation: typing.Optional[ContextOperation] = None
    collection_id: str
    last_error_code: typing.Optional[str] = None
    last_error_stage: typing.Optional[str] = None
    last_reconciled_at: typing.Optional[dt.datetime] = None
    mapped_point_count: typing.Optional[int] = None
    request_id: str
    status: PointStatusResponseStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
