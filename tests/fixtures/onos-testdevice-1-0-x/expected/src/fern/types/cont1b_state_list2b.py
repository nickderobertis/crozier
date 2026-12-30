

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Cont1BStateList2B(UniversalBaseModel):
    """
    A simple list of state items (single)
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    The list index
    """

    leaf3c: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string attribute in the list
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
