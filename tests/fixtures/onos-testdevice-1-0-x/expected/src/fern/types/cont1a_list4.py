

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cont1a_list4list4a_list import Cont1AList4List4AList


class Cont1AList4(UniversalBaseModel):
    """
    A list with a leafref index (single)
    """

    id: str = pydantic.Field()
    """
    Link to list2a names
    """

    leaf4b: typing.Optional[str] = pydantic.Field(default=None)
    """
    leaf 4a on list4a elements
    """

    list4a: typing.Optional[Cont1AList4List4AList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
