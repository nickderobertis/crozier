

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .stage_action import StageAction
from .stage_trigger import StageTrigger


class PipelineStage(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    name: str
    pipeline: typing.Optional[int] = None
    environment: int
    order: int
    trigger: StageTrigger
    actions: typing.List[StageAction]
    features: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
