

import datetime as dt
import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class A3D0997507D30B809Dddae561603021CResponse(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    lastname: typing.Optional[str] = None
    gender: typing.Optional[str] = None
    username: typing.Optional[str] = None
    email: typing.Optional[str] = None
    specialty_id: typing.Optional[int] = None
    birthdate: typing.Optional[dt.date] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
