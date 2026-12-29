

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_info import ModelInfo
from .scenario_info import ScenarioInfo


class ScenariosResponse(UniversalBaseModel):
    """
    Response listing all available scenarios, models, and providers.
    """

    scenarios: typing.List[ScenarioInfo]
    models: typing.List[ModelInfo]
    providers: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
