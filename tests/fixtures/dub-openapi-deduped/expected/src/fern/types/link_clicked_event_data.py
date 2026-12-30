

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .link_clicked_event_data_click import LinkClickedEventDataClick
from .link_clicked_event_data_link import LinkClickedEventDataLink


class LinkClickedEventData(UniversalBaseModel):
    click: LinkClickedEventDataClick
    link: LinkClickedEventDataLink

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
