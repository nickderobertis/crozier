

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_dispatch_options import JobDispatchOptions


class JobDispatchRequest(UniversalBaseModel):
    data: typing.Optional[typing.Any] = None
    options: typing.Optional[JobDispatchOptions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
