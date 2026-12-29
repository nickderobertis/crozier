

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_search_profile_state import SocialGraphApiProtoSearchProfileState


class SocialGraphApiProtoSearchProfileMetadata(UniversalBaseModel):
    """
    This proto represents metadata of the users SearchProfile like profile state, GOG account id etc.,
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountId"),
        pydantic.Field(
            alias="accountId",
            description="Unique contributor account id allocated by presence/janata infrastructure. This will be used in the frontend for various actions like reporting errors, photo uploads etc., go/boba-janata, go/cleanup-contributor-creation",
        ),
    ] = None
    """
    Unique contributor account id allocated by presence/janata infrastructure. This will be used in the frontend for various actions like reporting errors, photo uploads etc., go/boba-janata, go/cleanup-contributor-creation
    """

    account_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountMid"),
        pydantic.Field(
            alias="accountMid",
            description="Account KG entity mid assigned to this user required by old janata serving stack. This is not required anymore for serving. But might need it for historical purposes. See https://hume.google.com/edit/g/11gg6cyvch for more details.",
        ),
    ] = None
    """
    Account KG entity mid assigned to this user required by old janata serving stack. This is not required anymore for serving. But might need it for historical purposes. See https://hume.google.com/edit/g/11gg6cyvch for more details.
    """

    ares_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aresId"),
        pydantic.Field(alias="aresId", description="Ares id used for tracking the auto moderation."),
    ] = None
    """
    Ares id used for tracking the auto moderation.
    """

    state: typing.Optional[typing.List[SocialGraphApiProtoSearchProfileState]] = pydantic.Field(default=None)
    """
    Current state of the Search Profile.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
