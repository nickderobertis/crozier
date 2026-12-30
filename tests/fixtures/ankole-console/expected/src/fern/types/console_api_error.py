

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .console_api_error_detail import ConsoleApiErrorDetail


class ConsoleApiError(UniversalBaseModel):
    code: str
    details: typing.Optional[typing.List[ConsoleApiErrorDetail]] = None
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
