

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminStatusSchedulersDiscovery(UniversalBaseModel):
    running: bool
    tick_in_flight: typing_extensions.Annotated[
        bool, FieldMetadata(alias="tickInFlight"), pydantic.Field(alias="tickInFlight")
    ]
    tick_interval_ms: typing_extensions.Annotated[
        int, FieldMetadata(alias="tickIntervalMs"), pydantic.Field(alias="tickIntervalMs")
    ]
    minimum_sync_interval_ms: typing_extensions.Annotated[
        int, FieldMetadata(alias="minimumSyncIntervalMs"), pydantic.Field(alias="minimumSyncIntervalMs")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
