

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_move_verdict import ContainerYardMoveVerdict


class ContainerYardMoveMetadata(UniversalBaseModel):
    """
    Verdict for a single ``move_container`` call attached by ``call_id``.

    ``expected_from_slot`` / ``expected_to_slot`` are the batch container's
    ground-truth intake slot and target bay for the step the move targeted,
    useful for showing "expected vs submitted" inline.
    """

    step_index: int
    submitted_from_slot: int
    submitted_to_slot: int
    verdict: ContainerYardMoveVerdict
    accepted: bool
    soft_rejected: bool
    explanation: str
    expected_from_slot: typing.Optional[int] = None
    expected_to_slot: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
