

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class JsonapiErrorSource(UniversalBaseModel):
    """
    Serializer for the 'source' object in a JSON:API error.
    """

    pointer: typing.Optional[str] = pydantic.Field(default=None)
    """
    JSON Pointer to the value in the request document that caused the error
    """

    parameter: typing.Optional[str] = pydantic.Field(default=None)
    """
    URI query parameter that caused the error
    """

    header: typing.Optional[str] = pydantic.Field(default=None)
    """
    Request header name that caused the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
