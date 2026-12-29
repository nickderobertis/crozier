

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ScenarioInfo(UniversalBaseModel):
    """
    Metadata about a single scenario, including its available knobs files.
    """

    scenario_name: str
    knobs_files: typing.List[str]
    available_metrics: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
