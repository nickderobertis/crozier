

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelStatusResponse(UniversalBaseModel):
    """
    Response model for model training and system status.
    """

    active_models: int
    failed_models: int
    last_training: typing.Optional[dt.datetime] = None
    system_status: str
    total_analyses: int
    total_drawings: int
    total_models: int
    training_models: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
