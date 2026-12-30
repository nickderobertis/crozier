

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClassifierPornReferrerCounts(UniversalBaseModel):
    """
    ReferrerCounts stores how many referrers an images has and how many of them were classified as porn and as adult/softporn respectively. Note that a referrer is usually a landing page, but as of March 2011 this also includes referrers which an image can 'inherit' by propagating counts from near duplicate images.
    """

    adult: typing.Optional[int] = None
    porn: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of referrers which are classified as porn and as adult.
    """

    total: typing.Optional[int] = pydantic.Field(default=None)
    """
    Total number of referrers.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
