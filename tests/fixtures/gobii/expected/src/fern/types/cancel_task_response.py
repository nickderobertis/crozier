

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CancelTaskResponse(UniversalBaseModel):
    status: str = pydantic.Field()
    """
    Status of the task after cancellation.
    """

    message: str = pydantic.Field()
    """
    Message indicating the result of the cancellation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
