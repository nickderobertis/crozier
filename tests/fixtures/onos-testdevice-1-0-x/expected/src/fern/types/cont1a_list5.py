

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Cont1AList5(UniversalBaseModel):
    """
    A list with 2 keys (single)
    """

    key1: str = pydantic.Field()
    """
    key1 of list 5 - string
    """

    key2: int = pydantic.Field()
    """
    key2 of list 5 - number
    """

    leaf5a: typing.Optional[str] = pydantic.Field(default=None)
    """
    non key attribute of list 5 - string
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
