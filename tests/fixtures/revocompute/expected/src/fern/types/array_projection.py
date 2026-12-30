

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .array_projection_categorical_dtype import ArrayProjectionCategoricalDtype
from .array_projection_numeric_data_item import ArrayProjectionNumericDataItem


class ArrayProjection_Numeric(UniversalBaseModel):
    """
    A complete bounded projection. Numeric projections contain at most 1,048,576 elements and 8 MiB of decoded fixed-width data. Categorical projections contain at most 1,048,576 strings, 64 UTF-8 bytes per string, and 4 MiB of aggregate UTF-8 string data.
    """

    kind: typing.Literal["numeric"] = "numeric"
    dtype: str
    shape: typing.List[int]
    key: typing.Optional[str] = None
    total_elements: int
    data: typing.List[typing.Optional[ArrayProjectionNumericDataItem]]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class ArrayProjection_Categorical(UniversalBaseModel):
    """
    A complete bounded projection. Numeric projections contain at most 1,048,576 elements and 8 MiB of decoded fixed-width data. Categorical projections contain at most 1,048,576 strings, 64 UTF-8 bytes per string, and 4 MiB of aggregate UTF-8 string data.
    """

    kind: typing.Literal["categorical"] = "categorical"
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


ArrayProjection = typing_extensions.Annotated[
    typing.Union[ArrayProjection_Numeric, ArrayProjection_Categorical], pydantic.Field(discriminator="kind")
]
