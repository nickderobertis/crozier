

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .security_credentials_simple_secret_label_proto_type import SecurityCredentialsSimpleSecretLabelProtoType


class SecurityCredentialsSimpleSecretLabelProto(UniversalBaseModel):
    """
    SimpleSecretProto (in authenticator.proto) and SimpleSecretHolderProto (below) share the notion of a "label", which identifies a particular secret without (hopefully) revealing the secret. Note that a SimpleSecretLabel only disambiguates between secrets used to get access to some particular object. Two different secrets that apply to two different objects could have the same label. For example, in the common sharing model, each object has no more than one "auth key". Therefore, the label for an auth key simply has type = AUTH_KEY with no additional information. In theory, we could add some sort of resource ID to SimpleSecretLabel to make it more explicit. However, in practice, this is never really needed. A SimpleSecret for one object is never used to authorize a request on some other object, so there is no ambiguity. Also, since SimpleSecrets must obviously be unguessable, there is no risk that a SimpleSecret intended for one object will accidentally grant access to another.
    """

    capability_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="capabilityId"),
        pydantic.Field(
            alias="capabilityId",
            description="***DEPRECATED (3-Oct-2011) *** This field should be deleted when code stops using CAP_TOKEN labels. Used when type = CAP_TOKEN. When a CAP_TOKEN label appears in a SimpleSecretHolder Principal, |capability_id| must be filled in to identify one of the capabilities on the ACL. When a CAP_TOKEN label appears in a SimpleSecret Authenticator, it is NOT necessary to fill in |capability_id| -- ACL Service will find the ID by searching all capabilities on the ACL for one associated with the token given by the SimpleSecret's secret data. If |capability_id| is specified, though, then the Authenticator will only be accepted if it actually matches that particular token ID.",
        ),
    ] = None
    """
    ***DEPRECATED (3-Oct-2011) *** This field should be deleted when code stops using CAP_TOKEN labels. Used when type = CAP_TOKEN. When a CAP_TOKEN label appears in a SimpleSecretHolder Principal, |capability_id| must be filled in to identify one of the capabilities on the ACL. When a CAP_TOKEN label appears in a SimpleSecret Authenticator, it is NOT necessary to fill in |capability_id| -- ACL Service will find the ID by searching all capabilities on the ACL for one associated with the token given by the SimpleSecret's secret data. If |capability_id| is specified, though, then the Authenticator will only be accepted if it actually matches that particular token ID.
    """

    generic_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="genericLabel"),
        pydantic.Field(alias="genericLabel", description="Used when type = GENERIC_SECRET"),
    ] = None
    """
    Used when type = GENERIC_SECRET
    """

    invite_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="inviteId"),
        pydantic.Field(alias="inviteId", description="Used when type == INVITE."),
    ] = None
    """
    Used when type == INVITE.
    """

    type: typing.Optional[SecurityCredentialsSimpleSecretLabelProtoType] = pydantic.Field(default=None)
    """
    This is optional because required enums cannot be extended.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
