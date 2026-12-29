

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SamlConnectionsBetaUpdateConnectionByIdRequestAttributeMapping(UniversalBaseModel):
    """
    Define the atrtibute name mapping between Identity Provider and Clerk's user properties
    """

    user_id: typing.Optional[str] = None
    email_address: typing.Optional[str] = None
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
