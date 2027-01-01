

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ambassador_application_response_data import AmbassadorApplicationResponseData


class AmbassadorApplicationResponse(UniversalBaseModel):
    success: bool
    message: str
    data: AmbassadorApplicationResponseData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
