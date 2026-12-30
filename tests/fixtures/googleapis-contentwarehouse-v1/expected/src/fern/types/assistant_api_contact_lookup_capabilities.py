

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiContactLookupCapabilities(UniversalBaseModel):
    fallback_to_tethered_device: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fallbackToTetheredDevice"),
        pydantic.Field(
            alias="fallbackToTetheredDevice",
            description="If true, contact.LOOKUP should be routed to the tethered device (if present) if the tethered device supports contact.LOOKUP and the primary device does not.",
        ),
    ] = None
    """
    If true, contact.LOOKUP should be routed to the tethered device (if present) if the tethered device supports contact.LOOKUP and the primary device does not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
