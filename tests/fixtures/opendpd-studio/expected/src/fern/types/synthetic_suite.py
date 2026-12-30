

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .condition_set import ConditionSet
from .dataset_manifest import DatasetManifest
from .synthetic_suite_generator import SyntheticSuiteGenerator
from .synthetic_suite_request import SyntheticSuiteRequest


class SyntheticSuite(UniversalBaseModel):
    condition_set: ConditionSet
    datasets: typing.List[DatasetManifest]
    generator: typing.Optional[SyntheticSuiteGenerator] = None
    limitations: typing.List[str]
    request: SyntheticSuiteRequest

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
