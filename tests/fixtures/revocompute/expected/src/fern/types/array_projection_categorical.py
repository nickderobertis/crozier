

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .array_projection_categorical_dtype import ArrayProjectionCategoricalDtype


class ArrayProjectionCategorical(UniversalBaseModel):
    dtype: ArrayProjectionCategoricalDtype
    shape: typing.List[int]
    key: typing.Optional[str] = None
    total_elements: int
    data: typing.List[str]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
