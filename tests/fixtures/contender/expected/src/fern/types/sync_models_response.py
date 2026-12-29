

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider import Provider


class SyncModelsResponse(UniversalBaseModel):
    available_models: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="availableModels"), pydantic.Field(alias="availableModels")
    ]
    provider: Provider
    synced_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="syncedAt"), pydantic.Field(alias="syncedAt")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
