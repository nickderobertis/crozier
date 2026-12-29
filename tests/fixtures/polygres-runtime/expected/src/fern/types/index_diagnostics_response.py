

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .index_diagnostics_row import IndexDiagnosticsRow


class IndexDiagnosticsResponse(UniversalBaseModel):
    request_id: str
    rows: typing.List[IndexDiagnosticsRow]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
