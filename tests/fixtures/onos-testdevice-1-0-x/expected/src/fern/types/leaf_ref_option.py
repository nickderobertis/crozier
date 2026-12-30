

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LeafRefOption(UniversalBaseModel):
    """
    single label/value of the leafref option
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    label of the leafref option
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    value of the leafref option
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
