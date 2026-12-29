

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .custom_mappings import CustomMappings
from .first_name import FirstName
from .gender import Gender
from .id_or_null import IdOrNull
from .last_name import LastName
from .middle_name import MiddleName


class Person(UniversalBaseModel):
    birthday: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Date of birth
    """

    custom_mappings: typing.Optional[CustomMappings] = None
    deceased_on: typing.Optional[dt.date] = pydantic.Field(default=None)
    """
    Date of death
    """

    first_name: typing.Optional[FirstName] = None
    gender: typing.Optional[Gender] = None
    id: typing.Optional[IdOrNull] = None
    initials: typing.Optional[str] = pydantic.Field(default=None)
    """
    Initials of the person
    """

    last_name: typing.Optional[LastName] = None
    middle_name: typing.Optional[MiddleName] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
