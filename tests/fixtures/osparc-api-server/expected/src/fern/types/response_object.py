

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .output_message import OutputMessage
from .response_object_type import ResponseObjectType
from .response_status import ResponseStatus


class ResponseObject(UniversalBaseModel):
    """
    Response object returned by both POST and GET endpoints.
    """

    id: str
    object: typing.Optional[ResponseObjectType] = None
    background: typing.Optional[bool] = None
    error: typing.Optional[typing.Dict[str, typing.Optional[str]]] = None
    model: typing.Optional[str] = None
    output: typing.Optional[typing.List[OutputMessage]] = None
    status: ResponseStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
