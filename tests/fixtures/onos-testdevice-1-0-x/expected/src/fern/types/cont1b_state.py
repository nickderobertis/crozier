

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cont1b_state_list2b_list import Cont1BStateList2BList


class Cont1BState(UniversalBaseModel):
    """
    A second top level container - this one for state attributes. Edit symbol should not be visible
    """

    leaf2d: typing.Optional[int] = pydantic.Field(default=None)
    """
    A state attribute
    """

    list2b: typing.Optional[Cont1BStateList2BList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
