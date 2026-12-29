

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .saml_account_object import SamlAccountObject
from .saml_account_verification import SamlAccountVerification


class SamlAccount(UniversalBaseModel):
    id: str
    object: SamlAccountObject = pydantic.Field()
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    provider: str
    active: bool
    email_address: str
    first_name: typing.Optional[str] = None
    last_name: typing.Optional[str] = None
    provider_user_id: typing.Optional[str] = None
    public_metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    verification: typing.Optional[SamlAccountVerification] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
