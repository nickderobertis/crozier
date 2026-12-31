

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .edge_v2migration_status_enum import EdgeV2MigrationStatusEnum


class PatchedProjectUpdate(UniversalBaseModel):
    """
    Mixin to add read only status to fields in a given serializer based on the existence
    of a subscription and a black list of plan ids

    Example usage:

        class MySerializer(ReadOnlyIfNotValidPlanMixin, ModelSerializer):
            class Meta:
                model = MyModel
                fields = ("my_field",)

            invalid_plans = ("free",)
            field_names = ("my_field",)

            def get_subscription(self):
                return subscription
    """

    id: typing.Optional[int] = None
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    name: typing.Optional[str] = None
    organisation: typing.Optional[int] = None
    hide_disabled_flags: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true will exclude flags from SDK which are disabled
    """

    enable_dynamo_db: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true will sync environment data with dynamodb and allow access to dynamodb identities
    """

    migration_status: typing.Optional[str] = pydantic.Field(default=None)
    """
    Edge migration status of the project; can be one of: MIGRATION_SCHEDULED, MIGRATION_COMPLETED, MIGRATION_IN_PROGRESS, MIGRATION_NOT_STARTED, NOT_APPLICABLE
    """

    use_edge_identities: typing.Optional[bool] = None
    prevent_flag_defaults: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Prevent defaults from being set in all environments when creating a feature.
    """

    enable_realtime_updates: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable this to trigger a realtime(sse) event whenever the value of a flag changes
    """

    only_allow_lower_case_feature_names: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Used by UI to validate feature names
    """

    feature_name_regex: typing.Optional[str] = pydantic.Field(default=None)
    """
    Used for validating feature names
    """

    show_edge_identity_overrides_for_feature: typing.Optional[bool] = None
    stale_flags_limit_days: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of days without modification in any environment before a flag is considered stale.
    """

    edge_v2migration_status: typing_extensions.Annotated[
        typing.Optional[EdgeV2MigrationStatusEnum],
        FieldMetadata(alias="edge_v2_migration_status"),
        pydantic.Field(
            alias="edge_v2_migration_status",
            description="[Edge V2 migration] Project migration status. Set to `IN_PROGRESS` to trigger migration start.\n\n* `NOT_STARTED` - Not Started\n* `IN_PROGRESS` - In Progress\n* `COMPLETE` - Complete\n* `INCOMPLETE` - Incomplete (identity overrides skipped)",
        ),
    ] = None
    """
    [Edge V2 migration] Project migration status. Set to `IN_PROGRESS` to trigger migration start.
    
    * `NOT_STARTED` - Not Started
    * `IN_PROGRESS` - In Progress
    * `COMPLETE` - Complete
    * `INCOMPLETE` - Incomplete (identity overrides skipped)
    """

    minimum_change_request_approvals: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
