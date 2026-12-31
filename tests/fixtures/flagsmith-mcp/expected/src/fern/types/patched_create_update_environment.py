

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .metadata import Metadata


class PatchedCreateUpdateEnvironment(UniversalBaseModel):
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
    api_key: typing.Optional[str] = None
    description: typing.Optional[str] = None
    project: typing.Optional[int] = pydantic.Field(default=None)
    """
    Changing the project selected will remove all previous Feature States for the previously associated projects Features that are related to this Environment. New default Feature States will be created for the new selected projects Features for this Environment.
    """

    minimum_change_request_approvals: typing.Optional[int] = None
    allow_client_traits: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Allows clients using the client API key to set traits.
    """

    banner_text: typing.Optional[str] = None
    banner_colour: typing.Optional[str] = pydantic.Field(default=None)
    """
    hex code for the banner colour
    """

    hide_disabled_flags: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true will exclude flags from SDK which are disabled. NOTE: If set, this will override the project `hide_disabled_flags`
    """

    use_mv_v2evaluation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="use_mv_v2_evaluation"),
        pydantic.Field(
            alias="use_mv_v2_evaluation",
            description="To avoid breaking the API, we return this field as well.\n\nWarning: this will still mean that sending the `use_mv_v2_evaluation` field\n(e.g. in a PUT request) will not behave as expected but, since this is a minor\nissue, I think we can ignore.",
        ),
    ] = None
    """
    To avoid breaking the API, we return this field as well.
    
    Warning: this will still mean that sending the `use_mv_v2_evaluation` field
    (e.g. in a PUT request) will not behave as expected but, since this is a minor
    issue, I think we can ignore.
    """

    use_identity_composite_key_for_hashing: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable this to have consistent multivariate and percentage split evaluations across all SDKs (in local and server side mode)
    """

    hide_sensitive_data: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If true, will hide sensitive data(e.g: traits, description etc) from the SDK endpoints
    """

    use_v2feature_versioning: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="use_v2_feature_versioning"),
        pydantic.Field(alias="use_v2_feature_versioning"),
    ] = None
    use_identity_overrides_in_local_eval: typing.Optional[bool] = pydantic.Field(default=None)
    """
    When enabled, identity overrides will be included in the environment document
    """

    is_creating: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Attribute used to indicate when an environment is still being created (via clone for example)
    """

    metadata: typing.Optional[typing.List[Metadata]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
