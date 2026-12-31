

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .change_entry import ChangeEntry
from .changelog_row_source import ChangelogRowSource
from .changelog_row_triggered_by import ChangelogRowTriggeredBy


class ChangelogRow(UniversalBaseModel):
    """
    One change entry from the universal changelog feed, with the app and
    the snapshot it came from. A snapshot that recorded several changes
    gives one row for each.
    """

    id: str = pydantic.Field()
    """
    The snapshot's id and the entry's position in it, joined by a colon.
    """

    app_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appId"),
        pydantic.Field(alias="appId", description="Apple's numeric track ID, as a string."),
    ]
    """
    Apple's numeric track ID, as a string.
    """

    app_name: typing_extensions.Annotated[str, FieldMetadata(alias="appName"), pydantic.Field(alias="appName")]
    app_icon_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appIconUrl"), pydantic.Field(alias="appIconUrl")
    ] = None
    app_developer: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appDeveloper"), pydantic.Field(alias="appDeveloper")
    ] = None
    scraped_at: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="scrapedAt"),
        pydantic.Field(
            alias="scrapedAt",
            description="When the snapshot was taken (Unix ms). For a Wayback row, the date\nof the archive capture.",
        ),
    ]
    """
    When the snapshot was taken (Unix ms). For a Wayback row, the date
    of the archive capture.
    """

    source: ChangelogRowSource = pydantic.Field()
    """
    `wayback` marks a snapshot back-filled from the Internet Archive.
    """

    triggered_by: typing_extensions.Annotated[
        typing.Optional[ChangelogRowTriggeredBy],
        FieldMetadata(alias="triggeredBy"),
        pydantic.Field(
            alias="triggeredBy",
            description="What started the scrape. `sample` marks development seed data.\nNull on privacy-policy entries and on live rows written before the\napp recorded a trigger.",
        ),
    ] = None
    """
    What started the scrape. `sample` marks development seed data.
    Null on privacy-policy entries and on live rows written before the
    app recorded a trigger.
    """

    entry: ChangeEntry

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
