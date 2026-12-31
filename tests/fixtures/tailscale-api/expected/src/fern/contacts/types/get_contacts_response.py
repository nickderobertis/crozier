

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.contact import Contact


class GetContactsResponse(UniversalBaseModel):
    account: typing.Optional[Contact] = None
    support: typing.Optional[Contact] = None
    security: typing.Optional[Contact] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
