

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Cont1AList4List4A(UniversalBaseModel):
    """
    A list within a list with 2 keys as leaf refs (single)
    """

    displayname: typing.Optional[str] = pydantic.Field(default=None)
    """
    an optional display name attribute with 2 different length ranges
    """

    fkey1: str = pydantic.Field()
    """
    foreign key 1 - ref to list5a/key1
    """

    fkey2: int = pydantic.Field()
    """
    foreign key 2 - ref to list5a/key2
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
