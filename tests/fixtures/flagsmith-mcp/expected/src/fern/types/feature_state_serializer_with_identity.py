

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .feature_state_serializer_with_identity_feature_state_value import (
    FeatureStateSerializerWithIdentityFeatureStateValue,
)
from .identity import Identity
from .multivariate_feature_state_value import MultivariateFeatureStateValue


class FeatureStateSerializerWithIdentity(UniversalBaseModel):
    """
    Adds nested create feature
    """

    id: typing.Optional[int] = None
    feature_state_value: typing.Optional[FeatureStateSerializerWithIdentityFeatureStateValue] = None
    multivariate_feature_state_values: typing.Optional[typing.List[MultivariateFeatureStateValue]] = None
    identifier: typing.Optional[str] = pydantic.Field(default=None)
    """
    Can be passed as an alternative to `identity`
    """

    identity: Identity
    deleted_at: typing.Optional[dt.datetime] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    enabled: typing.Optional[bool] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    live_from: typing.Optional[dt.datetime] = None
    version: typing.Optional[int] = None
    feature: int
    environment: typing.Optional[int] = None
    feature_segment: typing.Optional[int] = None
    change_request: typing.Optional[int] = None
    environment_feature_version: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
