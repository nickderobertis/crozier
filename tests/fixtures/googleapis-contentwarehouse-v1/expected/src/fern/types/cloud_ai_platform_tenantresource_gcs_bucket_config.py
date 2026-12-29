

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CloudAiPlatformTenantresourceGcsBucketConfig(UniversalBaseModel):
    """
    The identity to configure a GCS bucket.
    """

    admins: typing.Optional[typing.List[str]] = None
    bucket_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bucketName"),
        pydantic.Field(
            alias="bucketName",
            description="Input/Output [Optional]. The name of a GCS bucket with max length of 63 chars. If not set, a random UUID will be generated as bucket name.",
        ),
    ] = None
    """
    Input/Output [Optional]. The name of a GCS bucket with max length of 63 chars. If not set, a random UUID will be generated as bucket name.
    """

    entity_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityName"),
        pydantic.Field(
            alias="entityName",
            description="Input/Output [Optional]. Only needed for per-entity tenant GCP resources. During Deprovision API, the on-demand deletion will only cover the tenant GCP resources with the specified entity name.",
        ),
    ] = None
    """
    Input/Output [Optional]. Only needed for per-entity tenant GCP resources. During Deprovision API, the on-demand deletion will only cover the tenant GCP resources with the specified entity name.
    """

    kms_key_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kmsKeyReference"),
        pydantic.Field(
            alias="kmsKeyReference",
            description="Input/Output [Optional]. The KMS key name or the KMS grant name used for CMEK encryption. Only set this field when provisioning new GCS bucket. For existing GCS bucket, this field will be ignored because CMEK re-encryption is not supported.",
        ),
    ] = None
    """
    Input/Output [Optional]. The KMS key name or the KMS grant name used for CMEK encryption. Only set this field when provisioning new GCS bucket. For existing GCS bucket, this field will be ignored because CMEK re-encryption is not supported.
    """

    ttl_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="ttlDays"),
        pydantic.Field(
            alias="ttlDays",
            description="Input/Output [Optional]. Only needed when the content in bucket need to be garbage collected within some amount of days.",
        ),
    ] = None
    """
    Input/Output [Optional]. Only needed when the content in bucket need to be garbage collected within some amount of days.
    """

    viewers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Input/Output [Required]. IAM roles (viewer/admin) put on the bucket.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
