

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .send_message import SendMessage


class Command(UniversalBaseModel):
    """
    LangGraph Command object for resuming with specific actions
    """

    resume: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Value to resume with (for interrupt_before/after)
    """

    update: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    State values to update before resuming
    """

    send: typing.Optional[typing.List[SendMessage]] = pydantic.Field(default=None)
    """
    Messages to send to specific nodes
    """

    goto: typing.Optional[str] = pydantic.Field(default=None)
    """
    Node to jump to (skip current)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
