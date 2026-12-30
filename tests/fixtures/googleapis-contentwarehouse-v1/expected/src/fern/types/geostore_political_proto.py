

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostorePoliticalProto(UniversalBaseModel):
    """
    This protocol buffer is included from feature.proto as an optional message. Political features represent the different ways that people are divided into geographical regions.
    """

    capital: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    Many political regions have a conceptual center (capitals of a country or a top-level division are examples). If set, the target feature must be a TYPE_LOCALITY feature.
    """

    claim: typing.Optional[typing.List[GeostoreFeatureIdProto]] = pydantic.Field(default=None)
    """
    Feature IDs of the features claimed by this feature's government that are not necessarily included in the feature's geometry.
    """

    gross_domestic_product_usd_millions: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="grossDomesticProductUsdMillions"),
        pydantic.Field(
            alias="grossDomesticProductUsdMillions",
            description="The Gross Domestic Product of the political region measured in millions of current United States dollars. It must not be negative.",
        ),
    ] = None
    """
    The Gross Domestic Product of the political region measured in millions of current United States dollars. It must not be negative.
    """

    literacy_percent: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="literacyPercent"),
        pydantic.Field(
            alias="literacyPercent",
            description="Percentage of population that are literate within a political region. It must be between 0 and 100.",
        ),
    ] = None
    """
    Percentage of population that are literate within a political region. It must be between 0 and 100.
    """

    population: typing.Optional[str] = pydantic.Field(default=None)
    """
    The number of people in this political region. This field is intended to store accurate population, not an estimation such as representative value for population range. It must not be negative.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
