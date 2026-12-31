

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrackerCapabilityDescriptor(UniversalBaseModel):
    authentication: bool
    claims: bool
    description: bool
    duplicate_search: typing_extensions.Annotated[
        bool, FieldMetadata(alias="duplicateSearch"), pydantic.Field(alias="duplicateSearch")
    ]
    dynamic_banned_groups: typing_extensions.Annotated[
        bool, FieldMetadata(alias="dynamicBannedGroups"), pydantic.Field(alias="dynamicBannedGroups")
    ]
    image_hosting: typing_extensions.Annotated[
        bool, FieldMetadata(alias="imageHosting"), pydantic.Field(alias="imageHosting")
    ]
    localized_metadata: typing_extensions.Annotated[
        bool, FieldMetadata(alias="localizedMetadata"), pydantic.Field(alias="localizedMetadata")
    ]
    metadata: bool
    rules: bool
    screenshot_requirement: typing_extensions.Annotated[
        bool, FieldMetadata(alias="screenshotRequirement"), pydantic.Field(alias="screenshotRequirement")
    ]
    static_banned_groups: typing_extensions.Annotated[
        bool, FieldMetadata(alias="staticBannedGroups"), pydantic.Field(alias="staticBannedGroups")
    ]
    torrent_personalization: typing_extensions.Annotated[
        bool, FieldMetadata(alias="torrentPersonalization"), pydantic.Field(alias="torrentPersonalization")
    ]
    tracker_data: typing_extensions.Annotated[
        bool, FieldMetadata(alias="trackerData"), pydantic.Field(alias="trackerData")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
