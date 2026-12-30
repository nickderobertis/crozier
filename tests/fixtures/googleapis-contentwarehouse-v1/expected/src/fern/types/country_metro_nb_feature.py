

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CountryMetroNbFeature(UniversalBaseModel):
    """
    A metro feature, keyed by NavBoost feature id V2. This can be a metro id, a boost, or extended in the future to add probabilities or weights.
    """

    enclosing_province_geotoken: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="enclosingProvinceGeotoken"),
        pydantic.Field(
            alias="enclosingProvinceGeotoken",
            description='The enclosing_province_geotoken is a 32 bit fingerprint of the state encosing the (metro) id. MetroId\'s can span multiple states. Enclosing geotoken is filled in with the state name for disambiguation. ProvinceGeotoken field is different as it indicates an "interest". Format: 32 bit fingerprint(__state__country).',
        ),
    ] = None
    """
    The enclosing_province_geotoken is a 32 bit fingerprint of the state encosing the (metro) id. MetroId's can span multiple states. Enclosing geotoken is filled in with the state name for disambiguation. ProvinceGeotoken field is different as it indicates an "interest". Format: 32 bit fingerprint(__state__country).
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    A 32 bit navboost v2 feature id encoding (country, language, metro). NavBoosterUtils class (google3/quality/navboost/nav_booster_utils.h) provides functions to decode this feature.
    """

    navboost: typing.Optional[float] = pydantic.Field(default=None)
    """
    This is the multiplier to apply to the result for this locale & query. NOTE: This is for serving purposes only and should not be populated in the index.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
