

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsSigningKeyPossessorProto(UniversalBaseModel):
    """
    Represents a principal who possesses a signing key corresponding to the verification key or keyset described here.
    """

    keymaster_key_type: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="keymasterKeyType"),
        pydantic.Field(
            alias="keymasterKeyType",
            description="This value must be from the KeyMetadata.Type enum in keymaster.proto.",
        ),
    ] = None
    """
    This value must be from the KeyMetadata.Type enum in keymaster.proto.
    """

    serialized_verification_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serializedVerificationKey"),
        pydantic.Field(
            alias="serializedVerificationKey",
            description="The actual verification key bytes corresponding to the above type.",
        ),
    ] = None
    """
    The actual verification key bytes corresponding to the above type.
    """

    serialized_verification_keyset: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serializedVerificationKeyset"),
        pydantic.Field(
            alias="serializedVerificationKeyset",
            description="The binary serialized Keymaster SerializedReader of a public keyset. The keyset must contain exactly one key. N.B.: If this field is populated, serialized_verification_key should be set to the empty string and keymaster_key_type should be set to zero.",
        ),
    ] = None
    """
    The binary serialized Keymaster SerializedReader of a public keyset. The keyset must contain exactly one key. N.B.: If this field is populated, serialized_verification_key should be set to the empty string and keymaster_key_type should be set to zero.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
