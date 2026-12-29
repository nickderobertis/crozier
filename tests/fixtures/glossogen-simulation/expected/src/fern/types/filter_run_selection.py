

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_status import RunStatus


class FilterRunSelection(UniversalBaseModel):
    """
    Runs named by the same filters the runs list uses.

    Mirrors the runs list without paging: ``scenario`` is OR-matched, ``labels``
    are AND-matched, ``run_id_contains`` is a case-insensitive substring of
    ``scenario/run_dir_name``, ``status`` restricts to one run status, and
    ``contains_agent_id`` keeps runs that registered that agent. Each ``knob``
    entry is one ``<knob><operator><value>`` condition on the run's recorded
    ``scenario_config``, and every one of them has to hold.

    Every filter empty means every run the caller can see.

    The set matches the list's own filters, so any selection the list can show is one
    the export can reproduce.
    """

    scenario: typing.List[str]
    labels: typing.List[str]
    run_id_contains: typing.Optional[str] = None
    status: typing.Optional[RunStatus] = None
    contains_agent_id: typing.Optional[str] = None
    knob: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
