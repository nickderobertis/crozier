

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .apps_dynamite_shared_segmented_membership_count import AppsDynamiteSharedSegmentedMembershipCount


class AppsDynamiteSharedSegmentedMembershipCounts(UniversalBaseModel):
    value: typing.Optional[typing.List[AppsDynamiteSharedSegmentedMembershipCount]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
