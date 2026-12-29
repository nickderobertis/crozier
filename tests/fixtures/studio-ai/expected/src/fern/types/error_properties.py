

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_properties_details import ErrorPropertiesDetails
from .error_properties_error import ErrorPropertiesError


class ErrorProperties(UniversalBaseModel):
    error: typing.Optional[ErrorPropertiesError] = None
    details: typing.Optional[ErrorPropertiesDetails] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
