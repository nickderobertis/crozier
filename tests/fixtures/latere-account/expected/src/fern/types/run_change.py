

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_change_held import RunChangeHeld
from .run_change_kind import RunChangeKind
from .run_change_state import RunChangeState


class RunChange(UniversalBaseModel):
    after: typing.Optional[str] = pydantic.Field(default=None)
    """
    The memory's file after the change, absent for one removed.
    """

    before: typing.Optional[str] = pydantic.Field(default=None)
    """
    The memory's file before the change, absent for one added.
    """

    description: str
    held: typing.Optional[RunChangeHeld] = pydantic.Field(default=None)
    """
    Why the change waits whatever the review mode: `yours`, a memory the person wrote.
    """

    id: str = pydantic.Field()
    """
    The memory's id in the run's scope.
    """

    kind: RunChangeKind
    name: str
    state: RunChangeState

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
