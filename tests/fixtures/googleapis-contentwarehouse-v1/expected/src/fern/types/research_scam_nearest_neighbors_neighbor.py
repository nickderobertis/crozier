

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_scam_generic_feature_vector import ResearchScamGenericFeatureVector


class ResearchScamNearestNeighborsNeighbor(UniversalBaseModel):
    crowding_attribute: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="crowdingAttribute"),
        pydantic.Field(
            alias="crowdingAttribute",
            description="If crowding is enabled, the crowding attribute of this neighbor will be stored here.",
        ),
    ] = None
    """
    If crowding is enabled, the crowding attribute of this neighbor will be stored here.
    """

    distance: typing.Optional[float] = pydantic.Field(default=None)
    """
    This could be exact or approximate distance.
    """

    docid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Neighbor data point. This field is set based on the data_id_str field in the GFV of the data point in the database (or SSTable key if data_id_str is not present), and thus can be arbitrary data, e.g. docid, URL, query string.
    """

    gfv: typing.Optional[ResearchScamGenericFeatureVector] = pydantic.Field(default=None)
    """
    The field isn't populated by default, but when enabled (eg, in the ground-truth pipeline), this field provides the original database GFV corresponding to this result.
    """

    metadata: typing.Optional[str] = pydantic.Field(default=None)
    """
    Metadata about the neighbor. This is returned under some configurations as a serialized proto. The specific proto depends on which metadata is configured to be returned.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
