

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .event_mapping_mode import EventMappingMode


class EventMapping(UniversalBaseModel):
    """
    Guided mappings use schema_fields graph_source expressions; raw mode evaluates one JSONata object transform.
    """

    mode: EventMappingMode
    jsonata: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
