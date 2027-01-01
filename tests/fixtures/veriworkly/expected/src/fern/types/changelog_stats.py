

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .changelog_stats_latest import ChangelogStatsLatest
from .changelog_stats_top_contributors_item import ChangelogStatsTopContributorsItem


class ChangelogStats(UniversalBaseModel):
    total_entries: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="totalEntries"), pydantic.Field(alias="totalEntries")
    ] = None
    major: typing.Optional[int] = None
    minor: typing.Optional[int] = None
    patch: typing.Optional[int] = None
    latest: typing.Optional[ChangelogStatsLatest] = pydantic.Field(default=None)
    """
    The most recently published entry, or `null` when the changelog is empty.
    """

    contributor_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contributorCount"),
        pydantic.Field(alias="contributorCount", description="Distinct pull-request authors across every entry."),
    ] = None
    """
    Distinct pull-request authors across every entry.
    """

    top_contributors: typing_extensions.Annotated[
        typing.Optional[typing.List[ChangelogStatsTopContributorsItem]],
        FieldMetadata(alias="topContributors"),
        pydantic.Field(alias="topContributors"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
