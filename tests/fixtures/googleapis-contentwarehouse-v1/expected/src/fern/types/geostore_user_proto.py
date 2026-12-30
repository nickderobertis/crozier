

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GeostoreUserProto(UniversalBaseModel):
    """
    UserProto identifies a (human) user of Geo Data. Its primary use is in describing the source of pieces of data (e.g. edits). It could be a simple identifier, but isn't so that we can store it in the clear while still preventing correlation between a user's contribution.
    """

    encrypted_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptedGaiaId"),
        pydantic.Field(
            alias="encryptedGaiaId",
            description='The user Gaia ID in encrypted form. Wipeout ids take value of "" in bytes.',
        ),
    ] = None
    """
    The user Gaia ID in encrypted form. Wipeout ids take value of "" in bytes.
    """

    encryption_key_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="encryptionKeyName"),
        pydantic.Field(
            alias="encryptionKeyName", description="Required. The name of the key used to encrypt the Gaia ID."
        ),
    ] = None
    """
    Required. The name of the key used to encrypt the Gaia ID.
    """

    keystore_config_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="keystoreConfigId"),
        pydantic.Field(
            alias="keystoreConfigId",
            description='Required (valid default provided). The config ID of the owner of the above encryption_key_name. This field must be set if the encryption key name is *not* "mapfacts_gaia_id_encryption_key".',
        ),
    ] = None
    """
    Required (valid default provided). The config ID of the owner of the above encryption_key_name. This field must be set if the encryption key name is *not* "mapfacts_gaia_id_encryption_key".
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    If possible, writers should set this to a full user email, including the domain. Readers should not assume that this is a well-formed email address. This field may only be set by Atlas, Pushpin and OneRing because they are internal tools which have a PWG exception to store textual usernames in the clear.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
