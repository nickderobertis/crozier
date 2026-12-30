

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider import Provider


class AdminProviderStatus(UniversalBaseModel):
    """
    Everything the Admin Menu needs to render one provider's card: key status + model config.
    Flat (not nested) so the frontend reads one object per provider.
    """

    available_models: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="availableModels"),
        pydantic.Field(alias="availableModels"),
    ] = None
    is_set: typing_extensions.Annotated[bool, FieldMetadata(alias="isSet"), pydantic.Field(alias="isSet")]
    last4: typing.Optional[str] = None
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
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
