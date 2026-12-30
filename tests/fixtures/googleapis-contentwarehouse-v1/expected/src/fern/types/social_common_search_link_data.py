

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialCommonSearchLinkData(UniversalBaseModel):
    """
    SearchLink metadata, for SEARCH_LINK segments. For a search link, the "text" field should contain the display text. This is currently not indexed.
    """

    kg_entity_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="kgEntityConfidence"),
        pydantic.Field(alias="kgEntityConfidence", description="For lightweight scoring in serving time."),
    ] = None
    """
    For lightweight scoring in serving time.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    MID of the KG entity being linked.
    """

    query_broadness_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="queryBroadnessScore"), pydantic.Field(alias="queryBroadnessScore")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
