

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abuseiam_age_restriction import AbuseiamAgeRestriction
from .abuseiam_constant_restriction import AbuseiamConstantRestriction
from .abuseiam_special_restriction import AbuseiamSpecialRestriction


class AbuseiamUserRestriction(UniversalBaseModel):
    """
    Describes restrictions on where the verdict applies. Please use {@code TakedownManager} to evaluate this proto.
    """

    age_restriction: typing_extensions.Annotated[
        typing.Optional[AbuseiamAgeRestriction],
        FieldMetadata(alias="ageRestriction"),
        pydantic.Field(alias="ageRestriction"),
    ] = None
    and_restriction: typing_extensions.Annotated[
        typing.Optional["AbuseiamAndRestriction"],
        FieldMetadata(alias="andRestriction"),
        pydantic.Field(alias="andRestriction", description="Operators"),
    ] = None
    """
    Operators
    """

    constant_restriction: typing_extensions.Annotated[
        typing.Optional[AbuseiamConstantRestriction],
        FieldMetadata(alias="constantRestriction"),
        pydantic.Field(alias="constantRestriction", description="Constant"),
    ] = None
    """
    Constant
    """

    geo_restriction: typing_extensions.Annotated[
        typing.Optional["AbuseiamGeoRestriction"],
        FieldMetadata(alias="geoRestriction"),
        pydantic.Field(alias="geoRestriction", description="Leaf Nodes"),
    ] = None
    """
    Leaf Nodes
    """

    not_restriction: typing_extensions.Annotated[
        typing.Optional["AbuseiamNotRestriction"],
        FieldMetadata(alias="notRestriction"),
        pydantic.Field(alias="notRestriction"),
    ] = None
    or_restriction: typing_extensions.Annotated[
        typing.Optional["AbuseiamOrRestriction"],
        FieldMetadata(alias="orRestriction"),
        pydantic.Field(alias="orRestriction"),
    ] = None
    special_restriction: typing_extensions.Annotated[
        typing.Optional[AbuseiamSpecialRestriction],
        FieldMetadata(alias="specialRestriction"),
        pydantic.Field(alias="specialRestriction"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .abuseiam_and_restriction import AbuseiamAndRestriction
from .abuseiam_geo_restriction import AbuseiamGeoRestriction
from .abuseiam_geo_restriction_locale import AbuseiamGeoRestrictionLocale
from .abuseiam_not_restriction import AbuseiamNotRestriction
from .abuseiam_or_restriction import AbuseiamOrRestriction

update_forward_refs(
    AbuseiamUserRestriction,
    AbuseiamAndRestriction=AbuseiamAndRestriction,
    AbuseiamGeoRestriction=AbuseiamGeoRestriction,
    AbuseiamGeoRestrictionLocale=AbuseiamGeoRestrictionLocale,
    AbuseiamNotRestriction=AbuseiamNotRestriction,
    AbuseiamOrRestriction=AbuseiamOrRestriction,
)
