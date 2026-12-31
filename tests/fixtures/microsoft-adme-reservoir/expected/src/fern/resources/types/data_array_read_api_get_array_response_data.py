

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DataArrayReadApiGetArrayResponseData(UniversalBaseModel):
    """
    Array content
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Array content (as an array or its base64 representation).
    """

    dimensions: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Number of items in each dimension
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
