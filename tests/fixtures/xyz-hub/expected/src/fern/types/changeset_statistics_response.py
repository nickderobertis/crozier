

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .changeset_statistics_response_max_version import ChangesetStatisticsResponseMaxVersion
from .changeset_statistics_response_min_version import ChangesetStatisticsResponseMinVersion


class ChangesetStatisticsResponse(UniversalBaseModel):
    """
    Summarizes statistics about Changesets
    """

    type: typing.Optional[str] = None
    min_version: typing_extensions.Annotated[
        typing.Optional[ChangesetStatisticsResponseMinVersion],
        FieldMetadata(alias="minVersion"),
        pydantic.Field(alias="minVersion"),
    ] = None
    max_version: typing_extensions.Annotated[
        typing.Optional[ChangesetStatisticsResponseMaxVersion],
        FieldMetadata(alias="maxVersion"),
        pydantic.Field(alias="maxVersion"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
