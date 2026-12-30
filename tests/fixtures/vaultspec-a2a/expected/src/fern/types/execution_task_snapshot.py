

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ExecutionTaskSnapshot(UniversalBaseModel):
    """
    Normalized execution task used in reconnect snapshots.
    """

    task_id: str
    name: str
    path: typing.Optional[typing.List[str]] = None
    has_error: typing.Optional[bool] = None
    error_type: typing.Optional[str] = None
    interrupt_ids: typing.Optional[typing.List[str]] = None
    interrupt_types: typing.Optional[typing.List[str]] = None
    has_nested_state: typing.Optional[bool] = None
    has_result: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
