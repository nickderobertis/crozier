

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .array_projection_numeric_data_item import ArrayProjectionNumericDataItem


class ArrayProjectionNumeric(UniversalBaseModel):
    dtype: str = pydantic.Field()
    """
    NumPy fixed-width numeric dtype including byte order.
    """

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
