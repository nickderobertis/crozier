

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .content import Content
from .context import Context


class ThirdPartyGenericCard(UniversalBaseModel):
    card_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cardId"),
        pydantic.Field(alias="cardId", description="Unique identifier for the card."),
    ] = None
    """
    Unique identifier for the card.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Category that the card belongs to.
    """

    content: typing.Optional[Content] = pydantic.Field(default=None)
    """
    [Required] Card content.
    """

    context: typing.Optional[Context] = pydantic.Field(default=None)
    """
    [Required] Context where the card should be triggered.
    """

    is_dismissible: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isDismissible"),
        pydantic.Field(alias="isDismissible", description="Whether the card can be dismissed."),
    ] = None
    """
    Whether the card can be dismissed.
    """

    priority: typing.Optional[int] = pydantic.Field(default=None)
    """
    Priority of the card, where 0 is the highest priority.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
