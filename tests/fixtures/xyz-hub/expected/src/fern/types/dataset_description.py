

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dataset_description_type import DatasetDescriptionType


class DatasetDescription(UniversalBaseModel):
    type: typing.Optional[DatasetDescriptionType] = pydantic.Field(default=None)
    """
    The type of the dataset
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
