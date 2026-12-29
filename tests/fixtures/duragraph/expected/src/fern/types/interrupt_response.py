

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .interrupt_response_interrupt_type import InterruptResponseInterruptType


class InterruptResponse(UniversalBaseModel):
    """
    Response when a run is interrupted
    """

    run_id: typing.Optional[str] = None
    thread_id: typing.Optional[str] = None
    status: typing.Optional[str] = None
    interrupt_type: typing.Optional[InterruptResponseInterruptType] = None
    node_id: typing.Optional[str] = None
    reason: typing.Optional[str] = None
    state: typing.Optional[typing.Dict[str, typing.Any]] = None
    tool_calls: typing.Optional[typing.List[typing.Dict[str, typing.Any]]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
