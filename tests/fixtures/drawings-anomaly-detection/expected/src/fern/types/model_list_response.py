

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .age_group_model_response import AgeGroupModelResponse


class ModelListResponse(UniversalBaseModel):
    """
    Response model for listing age group models.
    """

    active_count: int
    models: typing.List[AgeGroupModelResponse]
    total_count: int
    training_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
