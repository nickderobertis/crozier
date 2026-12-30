

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SchedulePreviewResponse(UniversalBaseModel):
    next_executions: typing_extensions.Annotated[
        typing.List[dt.datetime], FieldMetadata(alias="nextExecutions"), pydantic.Field(alias="nextExecutions")
    ]
    valid: bool
    error: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
