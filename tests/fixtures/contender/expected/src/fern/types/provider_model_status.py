

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider import Provider


class ProviderModelStatus(UniversalBaseModel):
    """
    Cached available models + the per-tier assignments for one provider.
    """

    available_models: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availableModels"),
        pydantic.Field(alias="availableModels"),
    ] = None
    provider: Provider
    synced_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="syncedAt"), pydantic.Field(alias="syncedAt")
    ] = None
    tier_cheap: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tierCheap"), pydantic.Field(alias="tierCheap")
    ] = None
    tier_fast: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tierFast"), pydantic.Field(alias="tierFast")
    ] = None
    tier_strong: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tierStrong"), pydantic.Field(alias="tierStrong")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
