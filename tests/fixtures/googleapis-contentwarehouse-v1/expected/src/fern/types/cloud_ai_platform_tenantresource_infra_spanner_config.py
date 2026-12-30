

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_ai_platform_tenantresource_infra_spanner_config_create_database_options import (
    CloudAiPlatformTenantresourceInfraSpannerConfigCreateDatabaseOptions,
)


class CloudAiPlatformTenantresourceInfraSpannerConfig(UniversalBaseModel):
    """
    The configuration for a spanner database provisioning. Next ID: 8
    """

    create_database_options: typing_extensions.Annotated[
        typing.Optional[CloudAiPlatformTenantresourceInfraSpannerConfigCreateDatabaseOptions],
        FieldMetadata(alias="createDatabaseOptions"),
        pydantic.Field(
            alias="createDatabaseOptions",
            description="Input [Optional]. The options to create a spanner database. Note: give the right options to ensure the right KMS key access audit logging and AxT logging in expected logging category.",
        ),
    ] = None
    """
    Input [Optional]. The options to create a spanner database. Note: give the right options to ensure the right KMS key access audit logging and AxT logging in expected logging category.
    """

    kms_key_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kmsKeyReference"),
        pydantic.Field(
            alias="kmsKeyReference",
            description="Input [Optional]. The KMS key name or the KMS grant name used for CMEK encryption. Only set this field when provisioning new Infra Spanner databases. For existing Infra Spanner databases, this field will be ignored because CMEK re-encryption is not supported. For example, projects//locations//keyRings//cryptoKeys/",
        ),
    ] = None
    """
    Input [Optional]. The KMS key name or the KMS grant name used for CMEK encryption. Only set this field when provisioning new Infra Spanner databases. For existing Infra Spanner databases, this field will be ignored because CMEK re-encryption is not supported. For example, projects//locations//keyRings//cryptoKeys/
    """

    sdl_bundle_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sdlBundlePath"),
        pydantic.Field(alias="sdlBundlePath", description="Input [Required]. The file path to the spanner SDL bundle."),
    ] = None
    """
    Input [Required]. The file path to the spanner SDL bundle.
    """

    spanner_borg_service_account: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spannerBorgServiceAccount"),
        pydantic.Field(
            alias="spannerBorgServiceAccount",
            description="Input [Optional]. The spanner borg service account for delegating the kms key to. For example, spanner-infra-cmek-nonprod@system.gserviceaccount.com, for the nonprod universe.",
        ),
    ] = None
    """
    Input [Optional]. The spanner borg service account for delegating the kms key to. For example, spanner-infra-cmek-nonprod@system.gserviceaccount.com, for the nonprod universe.
    """

    spanner_local_name_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spannerLocalNamePrefix"),
        pydantic.Field(alias="spannerLocalNamePrefix"),
    ] = None
    spanner_namespace: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="spannerNamespace"), pydantic.Field(alias="spannerNamespace")
    ] = None
    spanner_universe: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="spannerUniverse"),
        pydantic.Field(
            alias="spannerUniverse",
            description="Input [Required]. Every database in Spanner can be identified by the following path name: /span//:",
        ),
    ] = None
    """
    Input [Required]. Every database in Spanner can be identified by the following path name: /span//:
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
