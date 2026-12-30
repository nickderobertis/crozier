

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ItemsZeroItem(UniversalBaseModel):
    jid: str = pydantic.Field()
    """
    Address of item
    """

    node: typing.Optional[str] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Descriptive name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
