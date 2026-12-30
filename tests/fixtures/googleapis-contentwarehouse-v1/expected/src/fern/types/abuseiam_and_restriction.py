

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class AbuseiamAndRestriction(UniversalBaseModel):
    child: typing.Optional[typing.List["AbuseiamUserRestriction"]] = pydantic.Field(default=None)
    """
    This restriction applies if all of the children apply.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .abuseiam_geo_restriction import AbuseiamGeoRestriction
from .abuseiam_geo_restriction_locale import AbuseiamGeoRestrictionLocale
from .abuseiam_not_restriction import AbuseiamNotRestriction
from .abuseiam_or_restriction import AbuseiamOrRestriction
from .abuseiam_user_restriction import AbuseiamUserRestriction

update_forward_refs(
    AbuseiamAndRestriction,
    AbuseiamGeoRestriction=AbuseiamGeoRestriction,
    AbuseiamGeoRestrictionLocale=AbuseiamGeoRestrictionLocale,
    AbuseiamNotRestriction=AbuseiamNotRestriction,
    AbuseiamOrRestriction=AbuseiamOrRestriction,
    AbuseiamUserRestriction=AbuseiamUserRestriction,
)
