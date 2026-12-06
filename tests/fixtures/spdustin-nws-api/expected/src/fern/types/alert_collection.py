

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pagination_info import PaginationInfo


class AlertCollection(UniversalBaseModel):
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A title describing the alert collection
    """

    updated: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    The last time a change occurred to this collection
    """

    pagination: typing.Optional[PaginationInfo] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
