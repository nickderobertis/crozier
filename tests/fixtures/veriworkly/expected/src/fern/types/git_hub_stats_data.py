

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .git_hub_stats import GitHubStats


class GitHubStatsData(UniversalBaseModel):
    project_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="projectName"), pydantic.Field(alias="projectName")
    ] = None
    stats: typing.Optional[GitHubStats] = None
    synced_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="syncedAt"), pydantic.Field(alias="syncedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
