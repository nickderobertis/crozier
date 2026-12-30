

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .security_credentials_principal_proto import SecurityCredentialsPrincipalProto
from .social_stanza_moderation_info_moderator_type import SocialStanzaModerationInfoModeratorType


class SocialStanzaModerationInfo(UniversalBaseModel):
    """
    ModerationInfo stores the information of moderation for a stanza in a specific destination stream. Including who moderated and why.
    """

    moderation_reason: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="moderationReason"),
        pydantic.Field(
            alias="moderationReason", description="The reason why this stanza was moderated provided by client."
        ),
    ] = None
    """
    The reason why this stanza was moderated provided by client.
    """

    moderator: typing.Optional[SecurityCredentialsPrincipalProto] = None
    moderator_type: typing_extensions.Annotated[
        typing.Optional[SocialStanzaModerationInfoModeratorType],
        FieldMetadata(alias="moderatorType"),
        pydantic.Field(
            alias="moderatorType",
            description="Type of moderation. Semantically REQUIRED, http://go/required At write time, only ModeratorType.AUTO_MODERATOR is allowed. For all other cases, this information is inferred from the request at write time.",
        ),
    ] = None
    """
    Type of moderation. Semantically REQUIRED, http://go/required At write time, only ModeratorType.AUTO_MODERATOR is allowed. For all other cases, this information is inferred from the request at write time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
