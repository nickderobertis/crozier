

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_batch_item import ContainerYardBatchItem
from .container_yard_slot import ContainerYardSlot


class ContainerYardCaseSummary(UniversalBaseModel):
    """
    Per-round case metadata used by the round-detail panel.

    Mirrors the ``ContainerYardCaseStarted`` event, repackaged as a stable
    DTO so the frontend never has to touch raw event JSON.
    """

    round_number: int
    case_number: int
    round_time_budget_seconds: int
    yard_slot_count: int
    initial_row: typing.List[ContainerYardSlot]
    batch: typing.List[ContainerYardBatchItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
