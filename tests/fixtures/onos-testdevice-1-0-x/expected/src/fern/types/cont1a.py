

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cont1a_cont2a import Cont1ACont2A
from .cont1a_list2a_list import Cont1AList2AList
from .cont1a_list4list import Cont1AList4List
from .cont1a_list5list import Cont1AList5List


class Cont1A(UniversalBaseModel):
    """
    The top level container
    """

    cont2a: typing.Optional[Cont1ACont2A] = None
    leaf1a: typing.Optional[str] = pydantic.Field(default=None)
    """
    Leaf inside Container 1a
    """

    list2a: typing.Optional[Cont1AList2AList] = None
    list4: typing.Optional[Cont1AList4List] = None
    list5: typing.Optional[Cont1AList5List] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
