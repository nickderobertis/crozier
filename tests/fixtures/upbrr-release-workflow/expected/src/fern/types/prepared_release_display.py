

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .provider_display import ProviderDisplay
from .tracker_preview import TrackerPreview


class PreparedReleaseDisplay(UniversalBaseModel):
    providers: typing_extensions.Annotated[
        typing.List[ProviderDisplay], FieldMetadata(alias="Providers"), pydantic.Field(alias="Providers")
    ]
    release_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="ReleaseName"), pydantic.Field(alias="ReleaseName")
    ]
    tracker_data: typing_extensions.Annotated[
        typing.List[TrackerPreview], FieldMetadata(alias="TrackerData"), pydantic.Field(alias="TrackerData")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
