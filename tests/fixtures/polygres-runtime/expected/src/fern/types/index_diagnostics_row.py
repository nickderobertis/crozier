

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IndexDiagnosticsRow(UniversalBaseModel):
    access_method: str
    context_error: typing.Optional[str] = None
    index_name: str
    index_schema: str
    repair_advice: str
    sqlstate: typing.Optional[str] = None
    status: str
    table_name: str
    table_schema: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
