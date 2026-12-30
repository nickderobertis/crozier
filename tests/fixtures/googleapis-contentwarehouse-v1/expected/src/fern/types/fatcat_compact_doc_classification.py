

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .fatcat_compact_binary_classification import FatcatCompactBinaryClassification
from .fatcat_compact_rephil_clusters import FatcatCompactRephilClusters
from .fatcat_compact_taxonomic_classification import FatcatCompactTaxonomicClassification


class FatcatCompactDocClassification(UniversalBaseModel):
    """
    The result of PetacatAnnotator. Each result contains: 1. RephilClusters; 2. At most 5 verticals from each taxonomy, sorted by the probabilities in descending order. 3. Binary classification results about page types and sensitive content. The types of taxonomies include: verticals4, geo, verticals4_geo, products_services, icm_im_audiences and icm_im_audiences_dev.
    """

    binary: typing.Optional[typing.List[FatcatCompactBinaryClassification]] = None
    clusters: typing.Optional[FatcatCompactRephilClusters] = None
    epoch: typing.Optional[str] = None
    lang_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="langCode"), pydantic.Field(alias="langCode")
    ] = None
    rephil_model_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="rephilModelId"),
        pydantic.Field(
            alias="rephilModelId",
            description="The id of the Rephil model used to generate the Rephil clusters. If it is absent, Rephil 4 is assumed.",
        ),
    ] = None
    """
    The id of the Rephil model used to generate the Rephil clusters. If it is absent, Rephil 4 is assumed.
    """

    taxonomic: typing.Optional[typing.List[FatcatCompactTaxonomicClassification]] = None
    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    not needed if the url is the sstable / bigtable key used during intermediate processing only
    """

    weight: typing.Optional[str] = pydantic.Field(default=None)
    """
    The relative weight of this doc within a site, typically something like pagerank or navboost impressions. May be a large number (like an actual pageviews estimate), not limited to a small range.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
