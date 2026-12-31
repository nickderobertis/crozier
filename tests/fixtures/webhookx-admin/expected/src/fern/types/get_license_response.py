

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetLicenseResponse(UniversalBaseModel):
    id: typing.Optional[str] = None
    plan: typing.Optional[str] = None
    customer: typing.Optional[str] = None
    expired_at: typing.Optional[str] = None
    created_at: typing.Optional[str] = None
    version: typing.Optional[str] = None
    signature: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
