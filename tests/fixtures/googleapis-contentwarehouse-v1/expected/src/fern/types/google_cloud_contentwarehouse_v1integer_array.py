

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GoogleCloudContentwarehouseV1IntegerArray(UniversalBaseModel):
    """
    Integer values.
    """

    values: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    List of integer values.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
