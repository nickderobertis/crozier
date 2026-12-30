

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class AbuseiamNotRestriction(UniversalBaseModel):
    child: typing.Optional[typing.List["AbuseiamUserRestriction"]] = pydantic.Field(default=None)
    """
    This restriction applies if the child does not apply. Only one is allowed. "repeated" is used to avoid breaking Sawzall (See b/6758277).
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
from .abuseiam_or_restriction import AbuseiamOrRestriction
from .abuseiam_user_restriction import AbuseiamUserRestriction

update_forward_refs(
    AbuseiamNotRestriction,
    AbuseiamAndRestriction=AbuseiamAndRestriction,
    AbuseiamGeoRestriction=AbuseiamGeoRestriction,
    AbuseiamGeoRestrictionLocale=AbuseiamGeoRestrictionLocale,
    AbuseiamOrRestriction=AbuseiamOrRestriction,
    AbuseiamUserRestriction=AbuseiamUserRestriction,
)
