

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .result_run_citations_item import ResultRunCitationsItem
from .result_run_inputs_item import ResultRunInputsItem
from .result_run_method import ResultRunMethod
from .result_run_parameters_item import ResultRunParametersItem
from .result_run_walltime_seconds import ResultRunWalltimeSeconds


class ResultRun(UniversalBaseModel):
    method: ResultRunMethod
    inputs: typing.List[ResultRunInputsItem]
    parameters: typing.List[ResultRunParametersItem]
    submitted_at: typing.Optional[str] = None
    started_at: typing.Optional[str] = None
    finished_at: typing.Optional[str] = None
    walltime_seconds: typing.Optional[ResultRunWalltimeSeconds] = None
    citations: typing.List[ResultRunCitationsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
