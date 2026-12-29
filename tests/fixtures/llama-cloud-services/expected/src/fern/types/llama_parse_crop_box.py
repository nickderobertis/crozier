

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseCropBox(UniversalBaseModel):
    bottom: typing.Optional[float] = pydantic.Field(default=None)
    """
    Bottom boundary of crop box as ratio (0-1)
    """

    left: typing.Optional[float] = pydantic.Field(default=None)
    """
    Left boundary of crop box as ratio (0-1)
    """

    right: typing.Optional[float] = pydantic.Field(default=None)
    """
    Right boundary of crop box as ratio (0-1)
    """

    top: typing.Optional[float] = pydantic.Field(default=None)
    """
    Top boundary of crop box as ratio (0-1)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
