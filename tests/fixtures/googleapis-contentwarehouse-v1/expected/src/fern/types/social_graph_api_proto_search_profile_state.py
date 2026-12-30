

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_search_profile_state_type import SocialGraphApiProtoSearchProfileStateType


class SocialGraphApiProtoSearchProfileState(UniversalBaseModel):
    change_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="changeTimestamp"),
        pydantic.Field(alias="changeTimestamp", description="Timestamp of when the state was changed."),
    ] = None
    """
    Timestamp of when the state was changed.
    """

    display_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayTimestamp"),
        pydantic.Field(
            alias="displayTimestamp",
            description="This will be used to display status to the user at a set time. If set to a value after `change_timestamp`, the change will not be 'reflected' until this time.",
        ),
    ] = None
    """
    This will be used to display status to the user at a set time. If set to a value after `change_timestamp`, the change will not be 'reflected' until this time.
    """

    type: typing.Optional[SocialGraphApiProtoSearchProfileStateType] = pydantic.Field(default=None)
    """
    State that the UserProfile was changed to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
