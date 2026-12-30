

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .job_dispatch_options import JobDispatchOptions


class JobBatchDispatchItem(UniversalBaseModel):
    job_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobName"), pydantic.Field(alias="jobName")
    ] = None
    data: typing.Optional[typing.Any] = None
    options: typing.Optional[JobDispatchOptions] = None
    sequence: typing.Optional[int] = None
    due_utc: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="dueUtc"), pydantic.Field(alias="dueUtc")
    ] = None
    source_step: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sourceStep"), pydantic.Field(alias="sourceStep")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
