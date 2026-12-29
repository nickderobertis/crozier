

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .jsonapi_error_source import JsonapiErrorSource


class JsonapiErrorObject(UniversalBaseModel):
    """
    Serializer for a single JSON:API error object.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The HTTP status code applicable to this problem
    """

    code: typing.Optional[str] = pydantic.Field(default=None)
    """
    An application-specific error code
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A short, human-readable summary of the problem
    """

    detail: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable explanation specific to this occurrence of the problem
    """

    source: typing.Optional[JsonapiErrorSource] = pydantic.Field(default=None)
    """
    References to the primary source of the error
    """

    meta: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Non-standard meta-information about the error
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
