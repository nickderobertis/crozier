

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LicensedResourceSourceFeaturesDict(UniversalBaseModel):
    age: typing.Optional[str] = None
    date: dt.date
    ethnicity: typing.Optional[str] = None
    functionality: typing.Optional[str] = None
    height: typing.Optional[str] = None
    name: typing.Optional[str] = None
    sex: typing.Optional[str] = None
    species: typing.Optional[str] = None
    version: typing.Optional[str] = None
    weight: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
