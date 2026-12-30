

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link_clicked_event_data import LinkClickedEventData
from .link_clicked_event_event import LinkClickedEventEvent


class LinkClickedEvent(UniversalBaseModel):
    """
    Triggered when a link is clicked.
    """

    id: str
    event: LinkClickedEventEvent
    created_at: typing_extensions.Annotated[str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")]
    data: LinkClickedEventData

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
