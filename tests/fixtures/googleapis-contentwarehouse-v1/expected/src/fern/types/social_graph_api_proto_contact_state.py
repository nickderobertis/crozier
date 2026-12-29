

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_contact_deletion_context import SocialGraphApiProtoContactDeletionContext
from .social_graph_api_proto_contact_state_deletion_state import SocialGraphApiProtoContactStateDeletionState


class SocialGraphApiProtoContactState(UniversalBaseModel):
    """
    Contact state and related metadata. See go/fbs-contacts-trash.
    """

    deletion_context: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoContactDeletionContext],
        FieldMetadata(alias="deletionContext"),
        pydantic.Field(
            alias="deletionContext",
            description="A trashed contact may have deletion context set, which indicates where and when the contact was trashed. Deletion context is cleared when the contact is untrashed.",
        ),
    ] = None
    """
    A trashed contact may have deletion context set, which indicates where and when the contact was trashed. Deletion context is cleared when the contact is untrashed.
    """

    deletion_state: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoContactStateDeletionState],
        FieldMetadata(alias="deletionState"),
        pydantic.Field(alias="deletionState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
