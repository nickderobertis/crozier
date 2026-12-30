

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_anchor_indices import RepositoryWebrefAnchorIndices
from .repository_webref_localized_string import RepositoryWebrefLocalizedString


class RepositoryWebrefSimplifiedAnchor(UniversalBaseModel):
    """
    Represents a subpart of the anchor data of the docjoins, but is much smaller. When we build this SimplifiedAnchor from the anchor data of the docjoins, by specifying the option separate_onsite_anchors to SimplifiedAnchorsBuilder, we can also separate the onsite anchors from the other (offdomain) anchors. So onsite anchors and offdomain anchors will have their own count, score, normalized score, and total volume (.._offdomain and .._onsite fields). For example, if there are 10 onsite anchors and 20 offdomain anchors for the anchor text "mountain view", then the count_from_onsite is 10, and the count_from_offdomain is 20 when we separate onsite anchors out. Otherwise (if we don't separate onsite anchors), the count is 30 (10 + 20) and we don't have values in the .._offdomain and .._onsite fields.
    """

    anchor_indices: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefAnchorIndices],
        FieldMetadata(alias="anchorIndices"),
        pydantic.Field(
            alias="anchorIndices",
            description="The set of (equivalent from WebRef point of view) anchors used to produce this segment.",
        ),
    ] = None
    """
    The set of (equivalent from WebRef point of view) anchors used to produce this segment.
    """

    anchor_text: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLocalizedString],
        FieldMetadata(alias="anchorText"),
        pydantic.Field(
            alias="anchorText", description="The anchor text. Note that the normalized text is not populated."
        ),
    ] = None
    """
    The anchor text. Note that the normalized text is not populated.
    """

    count: typing.Optional[str] = pydantic.Field(default=None)
    """
    The number of times we see this anchor text.
    """

    count_from_offdomain: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countFromOffdomain"),
        pydantic.Field(
            alias="countFromOffdomain", description="Count, score, normalized score, and volume of offdomain anchors."
        ),
    ] = None
    """
    Count, score, normalized score, and volume of offdomain anchors.
    """

    count_from_onsite: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="countFromOnsite"),
        pydantic.Field(
            alias="countFromOnsite", description="Count, score, normalized score, and volume of onsite anchors."
        ),
    ] = None
    """
    Count, score, normalized score, and volume of onsite anchors.
    """

    normalized_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedScore"),
        pydantic.Field(
            alias="normalizedScore",
            description="The normalized score, which is computed from the score and the total_volume.",
        ),
    ] = None
    """
    The normalized score, which is computed from the score and the total_volume.
    """

    normalized_score_from_offdomain: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedScoreFromOffdomain"),
        pydantic.Field(alias="normalizedScoreFromOffdomain"),
    ] = None
    normalized_score_from_onsite: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizedScoreFromOnsite"),
        pydantic.Field(alias="normalizedScoreFromOnsite"),
    ] = None
    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The sum/aggregate of the anchor scores that have the same text.
    """

    score_from_fragment: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scoreFromFragment"),
        pydantic.Field(
            alias="scoreFromFragment",
            description="The sum/aggregate of the anchor scores that direct to a fragment and have the same text.",
        ),
    ] = None
    """
    The sum/aggregate of the anchor scores that direct to a fragment and have the same text.
    """

    score_from_offdomain: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="scoreFromOffdomain"), pydantic.Field(alias="scoreFromOffdomain")
    ] = None
    score_from_offdomain_fragment: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scoreFromOffdomainFragment"),
        pydantic.Field(alias="scoreFromOffdomainFragment"),
    ] = None
    score_from_onsite: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="scoreFromOnsite"), pydantic.Field(alias="scoreFromOnsite")
    ] = None
    score_from_onsite_fragment: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scoreFromOnsiteFragment"),
        pydantic.Field(alias="scoreFromOnsiteFragment"),
    ] = None
    score_from_redirect: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="scoreFromRedirect"),
        pydantic.Field(
            alias="scoreFromRedirect",
            description="The sum/aggregate of the anchor scores that direct to a different wiki title and have the same text. NOTE: url direct to a fragment score is not included in this value.",
        ),
    ] = None
    """
    The sum/aggregate of the anchor scores that direct to a different wiki title and have the same text. NOTE: url direct to a fragment score is not included in this value.
    """

    total_volume: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalVolume"),
        pydantic.Field(alias="totalVolume", description="The total score volume used for normalization."),
    ] = None
    """
    The total score volume used for normalization.
    """

    total_volume_from_offdomain: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalVolumeFromOffdomain"),
        pydantic.Field(alias="totalVolumeFromOffdomain"),
    ] = None
    total_volume_from_onsite: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalVolumeFromOnsite"),
        pydantic.Field(alias="totalVolumeFromOnsite"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
