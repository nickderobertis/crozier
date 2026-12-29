

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .memory_forgotten_list_forgotten_item_scope import MemoryForgottenListForgottenItemScope


class MemoryForgottenListForgottenItem(UniversalBaseModel):
    forgotten_at: dt.datetime
    id: str
    project: typing.Optional[str] = None
    purges_at: dt.datetime = pydantic.Field()
    """
    When it is gone for good.
    """

    scope: MemoryForgottenListForgottenItemScope
    size: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
