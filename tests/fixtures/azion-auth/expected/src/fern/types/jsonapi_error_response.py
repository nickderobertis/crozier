

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .jsonapi_error_object import JsonapiErrorObject


class JsonapiErrorResponse(UniversalBaseModel):
    """
    Serializer for a JSON:API error response.
    """

    errors: typing.List[JsonapiErrorObject] = pydantic.Field()
    """
    Array of error objects
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
