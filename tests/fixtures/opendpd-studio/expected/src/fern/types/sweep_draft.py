

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition_set import ConditionSet
from .dataset_ref import DatasetRef
from .sweep_draft_device import SweepDraftDevice
from .sweep_draft_mode import SweepDraftMode
from .sweep_draft_protocol_id import SweepDraftProtocolId
from .sweep_draft_tasks_item import SweepDraftTasksItem
from .sweep_method import SweepMethod


class SweepDraft(UniversalBaseModel):
    budgets: typing.Optional[typing.List[int]] = None
    condition_set: typing.Optional[ConditionSet] = None
    dataset: typing.Optional[DatasetRef] = None
    device: typing.Optional[SweepDraftDevice] = None
    fixed_pa_run_id: typing.Optional[str] = None
    max_runs: typing.Optional[int] = None
    max_wall_clock_seconds: typing.Optional[int] = None
    methods: typing.List[SweepMethod]
    metric_profile_id: typing.Optional[str] = None
    mode: SweepDraftMode
    protocol_id: typing.Optional[SweepDraftProtocolId] = None
    seeds: typing.Optional[typing.List[int]] = None
    tasks: typing.Optional[typing.List[SweepDraftTasksItem]] = None
    title: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
