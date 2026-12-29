

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .row_context_request import RowContextRequest
from .row_write_request_mode import RowWriteRequestMode


class RowWriteRequest(UniversalBaseModel):
    conflict_columns: typing.Optional[typing.List[str]] = None
    context: typing.Optional[RowContextRequest] = None
    mode: typing.Optional[RowWriteRequestMode] = None
    returning: typing.Optional[typing.List[str]] = None
    row: typing.Dict[str, typing.Any]
    update_columns: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
