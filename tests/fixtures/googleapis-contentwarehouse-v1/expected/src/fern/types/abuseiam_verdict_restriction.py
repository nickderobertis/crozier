

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .abuseiam_verdict_restriction_context import AbuseiamVerdictRestrictionContext


class AbuseiamVerdictRestriction(UniversalBaseModel):
    """
    Describes restrictions on where the verdict applies.
    """

    context: typing.Optional[typing.List[AbuseiamVerdictRestrictionContext]] = pydantic.Field(default=None)
    """
    For a restriction to apply, all contexts must be satisfied. For example, if context[0] is COUNTRY/'GERMANY' and context[1] is DESTINATION_STREAM/'gplus:SQUARE:knitting_discussion', then the verdict applies only when the 'knitting discussion' square is viewed from inside Germany. Please note that this is present for legacy reasons and users of this field would be migrated to use the user_restriction field defined below.
    """

    user_restriction: typing_extensions.Annotated[
        typing.Optional["AbuseiamUserRestriction"],
        FieldMetadata(alias="userRestriction"),
        pydantic.Field(
            alias="userRestriction",
            description="A boolean expression tree used to define the restrictions where the verdict applies. Please use java/com/google/ccc/abuse/abuseiam/client/TakedownManager.java to evaluate this proto.",
        ),
    ] = None
    """
    A boolean expression tree used to define the restrictions where the verdict applies. Please use java/com/google/ccc/abuse/abuseiam/client/TakedownManager.java to evaluate this proto.
    """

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
from .abuseiam_user_restriction import AbuseiamUserRestriction

update_forward_refs(
    AbuseiamVerdictRestriction,
    AbuseiamAndRestriction=AbuseiamAndRestriction,
    AbuseiamGeoRestriction=AbuseiamGeoRestriction,
    AbuseiamGeoRestrictionLocale=AbuseiamGeoRestrictionLocale,
    AbuseiamNotRestriction=AbuseiamNotRestriction,
    AbuseiamOrRestriction=AbuseiamOrRestriction,
    AbuseiamUserRestriction=AbuseiamUserRestriction,
)
