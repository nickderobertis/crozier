

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CredentialRequestEncryption(UniversalBaseModel):
    jwks: typing.Dict[str, typing.Any]
    enc_values_supported: typing.List[str]
    zip_values_supported: typing.Optional[typing.List[str]] = None
    encryption_required: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
