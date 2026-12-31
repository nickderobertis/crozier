

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .rule import Rule


class Filter(UniversalBaseModel):
    """
    Filter model
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ID of the filter
    """

    alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    The filter alias
    """

    channel: typing.Optional[str] = pydantic.Field(default=None)
    """
    The channel that created this filter.
    """

    created: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when filter was created
    """

    modified: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp when filter was last modified
    """

    rules: typing.List[Rule] = pydantic.Field()
    """
    The filter rules.
    If more than one rule exists, there will be an implicit AND-condition between the rules.
    I.e. all rules must evaluate to true in order to pass the filter.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
