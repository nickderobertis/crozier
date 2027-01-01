

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .feature_flag_code_references_repository_count import FeatureFlagCodeReferencesRepositoryCount
from .feature_state_serializer_small import FeatureStateSerializerSmall
from .metadata import Metadata
from .nested_multivariate_feature_option import NestedMultivariateFeatureOption
from .type_d77enum import TypeD77Enum
from .user_list import UserList
from .user_permission_group_summary import UserPermissionGroupSummary


class PatchedUpdateFeature(UniversalBaseModel):
    """
    prevent users from changing certain values after creation
    """

    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    type: typing.Optional[TypeD77Enum] = None
    default_enabled: typing.Optional[bool] = None
    initial_value: typing.Optional[str] = None
    created_date: typing.Optional[dt.datetime] = None
    description: typing.Optional[str] = None
    tags: typing.Optional[typing.List[int]] = None
    multivariate_options: typing.Optional[typing.List[NestedMultivariateFeatureOption]] = None
    is_archived: typing.Optional[bool] = None
    owners: typing.Optional[typing.List[UserList]] = None
    group_owners: typing.Optional[typing.List[UserPermissionGroupSummary]] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    project: typing.Optional[int] = pydantic.Field(default=None)
    """
    Changing the project selected will remove previous Feature States for the previously associated projects Environments that are related to this Feature. New default Feature States will be created for the new selected projects Environments for this Feature. Also this will remove any Tags associated with a feature as Tags are Project defined
    """

    environment_feature_state: typing.Optional[FeatureStateSerializerSmall] = None
    segment_feature_state: typing.Optional[FeatureStateSerializerSmall] = None
    num_segment_overrides: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of segment overrides that exist for the given feature in the environment provided by the `environment` query parameter.
    """

    num_identity_overrides: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of identity overrides that exist for the given feature in the environment provided by the `environment` query parameter. Note: will return null for Edge enabled projects.
    """

    is_num_identity_overrides_complete: typing.Optional[bool] = None
    is_server_key_only: typing.Optional[bool] = None
    last_modified_in_any_environment: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Datetime representing the last time that the feature was modified in any environment in the given project. Note: requires feature versioning v2 enabled on the environment.
    """

    last_modified_in_current_environment: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Datetime representing the last time that the feature was modified in any environment in the current environment. Note: requires that the environment query parameter is passed and feature versioning v2 enabled on the environment.
    """

    metadata: typing.Optional[typing.List[Metadata]] = None
    code_references_counts: typing.Optional[typing.List[FeatureFlagCodeReferencesRepositoryCount]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
