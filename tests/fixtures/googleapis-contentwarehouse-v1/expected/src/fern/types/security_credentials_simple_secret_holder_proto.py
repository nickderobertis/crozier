

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .security_credentials_simple_secret_label_proto import SecurityCredentialsSimpleSecretLabelProto


class SecurityCredentialsSimpleSecretHolderProto(UniversalBaseModel):
    """
    Represents a principal which possesses a particular, presumably secret, string. Useful for things like "auth keys," used for anonymous sharing. Since representing this principal with the actual secret included reveals the secret, it's best if the requisite condition is enforced in some other way, for example via Keystore wrapping attributes (Keystore will unwrap only if the specified secret, aka "attribute", is presented). All that's stored here is an identifying label.
    """

    label: typing.Optional[SecurityCredentialsSimpleSecretLabelProto] = pydantic.Field(default=None)
    """
    A descriptive label to help identify a relevant ACL entry or otherwise disambiguate this instance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
