

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Company(UniversalBaseModel):
    id: typing.Optional[int] = None
    gdpr_tos: typing.Optional[bool] = None
    legal_name: typing.Optional[str] = None
    locale: typing.Optional[str] = None
    logo: typing.Optional[str] = None
    name: typing.Optional[str] = None
    onboarded_on: typing.Optional[str] = None
    subscription_plan: typing.Optional[str] = None
    tin: typing.Optional[str] = None
    to_be_deleted: typing.Optional[bool] = None
    tos: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
