

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom_create_segment_override_feature_segment import CustomCreateSegmentOverrideFeatureSegment
from .feature_state_value import FeatureStateValue
from .multivariate_feature_state_value import MultivariateFeatureStateValue


class PatchedCustomEnvironmentFeatureVersionFeatureState(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    feature: typing.Optional[int] = None
    enabled: typing.Optional[bool] = None
    feature_state_value: typing.Optional[FeatureStateValue] = None
    feature_segment: typing.Optional[CustomCreateSegmentOverrideFeatureSegment] = None
    deleted_at: typing.Optional[dt.datetime] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    live_from: typing.Optional[dt.datetime] = None
    environment: typing.Optional[int] = None
    identity: typing.Optional[int] = None
    change_request: typing.Optional[int] = None
    multivariate_feature_state_values: typing.Optional[typing.List[MultivariateFeatureStateValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
