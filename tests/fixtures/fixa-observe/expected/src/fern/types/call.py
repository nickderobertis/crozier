

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .call_result import CallResult
from .call_status import CallStatus


class Call(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    the id of the call
    """

    status: CallStatus = pydantic.Field()
    """
    the status of the call
    """

    result: CallResult = pydantic.Field()
    """
    the result of the call
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
