

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_format_json_object_type import ResponseFormatJsonObjectType


class ResponseFormatJsonObject(UniversalBaseModel):
    type: ResponseFormatJsonObjectType = pydantic.Field()
    """
    The type of response format being defined: `json_object`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
