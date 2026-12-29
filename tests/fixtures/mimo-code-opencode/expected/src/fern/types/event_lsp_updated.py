

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_lsp_updated_properties import EventLspUpdatedProperties
from .event_lsp_updated_type import EventLspUpdatedType


class EventLspUpdated(UniversalBaseModel):
    type: EventLspUpdatedType
    properties: EventLspUpdatedProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
