

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interaction_type import InteractionType
from .principal import Principal


class Interaction(UniversalBaseModel):
    """
    Represents an interaction between a user and an item.
    """

    interaction_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="interactionTime"),
        pydantic.Field(
            alias="interactionTime",
            description="The time when the user acted on the item. If multiple actions of the same type exist for a single user, only the most recent action is recorded.",
        ),
    ] = None
    """
    The time when the user acted on the item. If multiple actions of the same type exist for a single user, only the most recent action is recorded.
    """

    principal: typing.Optional[Principal] = pydantic.Field(default=None)
    """
    The user that acted on the item.
    """

    type: typing.Optional[InteractionType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
