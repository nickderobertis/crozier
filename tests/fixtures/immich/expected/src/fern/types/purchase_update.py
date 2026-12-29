

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PurchaseUpdate(UniversalBaseModel):
    hide_buy_button_until: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hideBuyButtonUntil"),
        pydantic.Field(alias="hideBuyButtonUntil", description="Date until which to hide buy button"),
    ] = None
    """
    Date until which to hide buy button
    """

    show_support_badge: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="showSupportBadge"),
        pydantic.Field(alias="showSupportBadge", description="Whether to show support badge"),
    ] = None
    """
    Whether to show support badge
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
