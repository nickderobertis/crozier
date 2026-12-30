

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class AbuseiamGeoRestrictionLocale(UniversalBaseModel):
    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    The location where the restriction applies. Defaults to the "The world". See go/iii.
    """

    restriction: typing.Optional["AbuseiamUserRestriction"] = pydantic.Field(default=None)
    """
    The UserRestriction that applies to this location. If not specified evaluates to true.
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
from .abuseiam_not_restriction import AbuseiamNotRestriction
from .abuseiam_or_restriction import AbuseiamOrRestriction
from .abuseiam_user_restriction import AbuseiamUserRestriction

update_forward_refs(
    AbuseiamGeoRestrictionLocale,
    AbuseiamAndRestriction=AbuseiamAndRestriction,
    AbuseiamGeoRestriction=AbuseiamGeoRestriction,
    AbuseiamNotRestriction=AbuseiamNotRestriction,
    AbuseiamOrRestriction=AbuseiamOrRestriction,
    AbuseiamUserRestriction=AbuseiamUserRestriction,
)
