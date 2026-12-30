

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_nsr_experimental_nsr_team_data import QualityNsrExperimentalNsrTeamData


class QualityNsrExperimentalNsrTeamWsjData(UniversalBaseModel):
    """
    This is a wrapper needed for the WSJ corpus. We want the WSJ RPCs to inject both the experimental_data and the keys, and as of June 2022 these need to be first level members of the proto.
    """

    experimental_nsr_team_data: typing_extensions.Annotated[
        typing.Optional[QualityNsrExperimentalNsrTeamData],
        FieldMetadata(alias="experimentalNsrTeamData"),
        pydantic.Field(alias="experimentalNsrTeamData"),
    ] = None
    lookup_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lookupKey"),
        pydantic.Field(
            alias="lookupKey",
            description="The key used to lookup this data in the WSJ corpus. The WSJ data is sitechunk-level, however the documents in the MDU shards are simply urls. WSJ does a mapping from url -> {primary_chunk, secondary, fallbacks, etc.} and retrieves all the keys from the corpus. This lookup key field will keep track of which key was used for this particular lookup.",
        ),
    ] = None
    """
    The key used to lookup this data in the WSJ corpus. The WSJ data is sitechunk-level, however the documents in the MDU shards are simply urls. WSJ does a mapping from url -> {primary_chunk, secondary, fallbacks, etc.} and retrieves all the keys from the corpus. This lookup key field will keep track of which key was used for this particular lookup.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
