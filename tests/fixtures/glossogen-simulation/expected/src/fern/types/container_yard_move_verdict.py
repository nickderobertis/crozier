

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ContainerYardMoveVerdict(UniversalBaseModel):
    """
    World's per-criterion verdict on a ``move_container`` call.

    ``from_slot_occupied`` / ``to_slot_empty`` are the structural checks (a
    violation is a soft reject the operator can retry).
    ``from_slot_correct`` / ``to_slot_correct`` compare against the batch
    assignment (a structurally valid but incorrect move fails the round).
    """

    from_slot_occupied: bool
    to_slot_empty: bool
    from_slot_correct: bool
    to_slot_correct: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
