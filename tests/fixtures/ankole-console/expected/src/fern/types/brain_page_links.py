

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_page_links_incoming_item import BrainPageLinksIncomingItem
from .brain_page_links_outgoing_item import BrainPageLinksOutgoingItem


class BrainPageLinks(UniversalBaseModel):
    incoming: typing.List[BrainPageLinksIncomingItem]
    outgoing: typing.List[BrainPageLinksOutgoingItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
