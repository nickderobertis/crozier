

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deplio_error import DeplioError
from .deplio_warning import DeplioWarning


class ErrorResponse(UniversalBaseModel):
    warnings: typing.List[DeplioWarning]
    message: str
    errors: typing.List[DeplioError]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
