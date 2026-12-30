

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CustomFieldValue(UniversalBaseModel):
    """
    A custom field value for one employee.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The custom field name this value belongs to.
    """

    value: typing.Optional[str] = pydantic.Field(default=None)
    """
    The stored value (JSON-encoded for multi-select fields).
    """

    updated: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
