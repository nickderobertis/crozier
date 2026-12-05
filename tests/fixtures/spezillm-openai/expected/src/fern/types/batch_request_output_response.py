

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BatchRequestOutputResponse(UniversalBaseModel):
    status_code: typing.Optional[int] = pydantic.Field(default=None)
    """
    The HTTP status code of the response
    """

    request_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    An unique identifier for the OpenAI API request. Please include this request ID when contacting support.
    """

    body: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The JSON body of the response
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
