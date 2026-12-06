

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sortable_type import SortableType


class Sortable(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    identifier of the attribute that can be used in sortby
    """

    type: SortableType = pydantic.Field()
    """
    the property type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
