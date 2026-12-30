

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .security_credentials_principal_proto import SecurityCredentialsPrincipalProto


class SocialCommonUserMentionData(UniversalBaseModel):
    """
    Person metadata, for USER_MENTION segments. Should always contain at least one of user_gaia_id, user_id, email or user. The exact set of populated fields may differ depending on the context and the level in the serving stack; for example, emails will be elided on the viewing path. But as a general rule, a proto having any one of the four is valid, subject to the standard constraints of the applied annotations -- that is, communication between servers and clients will ignore jspb.ignore fields, and communication between servers and other servers (or between servers and storage) will ignore client_only fields. For more on the annotations, see the comments in social/common/segment_annotations.proto
    """

    email: typing.Optional[str] = None
    user: typing.Optional[SecurityCredentialsPrincipalProto] = pydantic.Field(default=None)
    """
    If the principal is backed by a gaia id, DO NOT use this field. Use user_gaia_id/user_id fields instead.
    """

    user_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userGaiaId"),
        pydantic.Field(alias="userGaiaId", description="An unobfuscated gaia ID:"),
    ] = None
    """
    An unobfuscated gaia ID:
    """

    user_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userId"),
        pydantic.Field(alias="userId", description="An obfuscated gaia ID:"),
    ] = None
    """
    An obfuscated gaia ID:
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
