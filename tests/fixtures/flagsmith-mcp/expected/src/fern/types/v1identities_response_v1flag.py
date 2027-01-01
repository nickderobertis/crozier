

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .v1identities_response_feature import V1IdentitiesResponseFeature
from .v1identities_response_v1flag_feature_state_value import V1IdentitiesResponseV1FlagFeatureStateValue


class V1IdentitiesResponseV1Flag(UniversalBaseModel):
    """
    Represents a single flag (feature state) returned by the Flagsmith SDK.
    """

    feature: V1IdentitiesResponseFeature
    enabled: bool
    feature_state_value: typing.Optional[V1IdentitiesResponseV1FlagFeatureStateValue] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
