

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .container_yard_case_summary import ContainerYardCaseSummary
from .container_yard_move_metadata import ContainerYardMoveMetadata


class ContainerYardRunExtras(UniversalBaseModel):
    """
    Scenario-specific run-detail payload surfaced for container-yard runs.
    """

    cases: typing.List[ContainerYardCaseSummary]
    move_metadata_by_call_id: typing.Dict[str, ContainerYardMoveMetadata]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
