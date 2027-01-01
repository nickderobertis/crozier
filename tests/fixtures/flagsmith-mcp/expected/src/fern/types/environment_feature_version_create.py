

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom_environment_feature_version_feature_state import CustomEnvironmentFeatureVersionFeatureState


class EnvironmentFeatureVersionCreate(UniversalBaseModel):
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    published: typing.Optional[bool] = None
    live_from: typing.Optional[dt.datetime] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    is_live: typing.Optional[bool] = None
    published_by: typing.Optional[int] = None
    created_by: typing.Optional[int] = None
    description: typing.Optional[str] = None
    feature_states_to_create: typing.Optional[typing.List[CustomEnvironmentFeatureVersionFeatureState]] = (
        pydantic.Field(default=None)
    )
    """
    Array of feature states that will be created in the new version. Note: these can only include segment overrides.
    """

    feature_states_to_update: typing.Optional[typing.List[CustomEnvironmentFeatureVersionFeatureState]] = (
        pydantic.Field(default=None)
    )
    """
    Array of feature states to update in the new version.
    """

    segment_ids_to_delete_overrides: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    List of segment ids for which the segment overrides will be removed in the new version.
    """

    publish_immediately: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Boolean to confirm whether the new version should be publish immediately or not.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
