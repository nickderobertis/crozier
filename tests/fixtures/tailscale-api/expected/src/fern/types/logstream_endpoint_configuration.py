

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .log_type import LogType
from .logstream_endpoint_configuration_compression_format import LogstreamEndpointConfigurationCompressionFormat
from .logstream_endpoint_configuration_destination_type import LogstreamEndpointConfigurationDestinationType
from .logstream_endpoint_configuration_s3authentication_type import LogstreamEndpointConfigurationS3AuthenticationType


class LogstreamEndpointConfiguration(UniversalBaseModel):
    """
    The current configuration of a log streaming endpoint.
    """

    log_type: typing_extensions.Annotated[
        typing.Optional[LogType],
        FieldMetadata(alias="logType"),
        pydantic.Field(alias="logType", description="The type of log that is streamed to this endpoint."),
    ] = None
    """
    The type of log that is streamed to this endpoint.
    """

    destination_type: typing_extensions.Annotated[
        typing.Optional[LogstreamEndpointConfigurationDestinationType],
        FieldMetadata(alias="destinationType"),
        pydantic.Field(alias="destinationType", description="The type of system to which logs are being streamed."),
    ] = None
    """
    The type of system to which logs are being streamed.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to which log streams are being posted. If the DestinationType is `s3`, the URL may be (and often is) empty to use the official Amazon S3 endpoint.
    """

    user: typing.Optional[str] = pydantic.Field(default=None)
    """
    The username with which log streams to this endpoint are authenticated.
    """

    upload_period_minutes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="uploadPeriodMinutes"),
        pydantic.Field(
            alias="uploadPeriodMinutes",
            description="An optional number of minutes to wait in between uploading new logs. If the quantity of logs does not fit within a single upload, multiple uploads will be made.",
        ),
    ] = None
    """
    An optional number of minutes to wait in between uploading new logs. If the quantity of logs does not fit within a single upload, multiple uploads will be made.
    """

    compression_format: typing_extensions.Annotated[
        typing.Optional[LogstreamEndpointConfigurationCompressionFormat],
        FieldMetadata(alias="compressionFormat"),
        pydantic.Field(
            alias="compressionFormat",
            description="The compression algorithm with which to compress logs. `none` disables compression. Defaults to `none`.",
        ),
    ] = None
    """
    The compression algorithm with which to compress logs. `none` disables compression. Defaults to `none`.
    """

    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    The token/password with which log streams to this endpoint should be authenticated.
    """

    s3bucket: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3Bucket"),
        pydantic.Field(alias="s3Bucket", description="The S3 bucket name. Required if the destinationType is `s3`."),
    ] = None
    """
    The S3 bucket name. Required if the destinationType is `s3`.
    """

    s3region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3Region"),
        pydantic.Field(
            alias="s3Region",
            description="The region in which the S3 bucket is located. Required if the destinationType is `s3`.",
        ),
    ] = None
    """
    The region in which the S3 bucket is located. Required if the destinationType is `s3`.
    """

    s3key_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3KeyPrefix"),
        pydantic.Field(
            alias="s3KeyPrefix", description="An optional S3 key prefix to prepend to the auto-generated S3 key name."
        ),
    ] = None
    """
    An optional S3 key prefix to prepend to the auto-generated S3 key name.
    """

    s3authentication_type: typing_extensions.Annotated[
        typing.Optional[LogstreamEndpointConfigurationS3AuthenticationType],
        FieldMetadata(alias="s3AuthenticationType"),
        pydantic.Field(
            alias="s3AuthenticationType",
            description="What type of authentication to use for S3. Required if the destinationType is `s3`. Tailscale recommends using `rolearn`. See [Amazon documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).",
        ),
    ] = None
    """
    What type of authentication to use for S3. Required if the destinationType is `s3`. Tailscale recommends using `rolearn`. See [Amazon documentation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html).
    """

    s3access_key_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3AccessKeyId"),
        pydantic.Field(
            alias="s3AccessKeyId",
            description="The S3 access key ID. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.",
        ),
    ] = None
    """
    The S3 access key ID. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.
    """

    s3secret_access_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3SecretAccessKey"),
        pydantic.Field(
            alias="s3SecretAccessKey",
            description="The S3 secret access key. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.",
        ),
    ] = None
    """
    The S3 secret access key. Required if the destinationType is `s3` and `authenticationType` is `accesskey`.
    """

    s3role_arn: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3RoleArn"),
        pydantic.Field(
            alias="s3RoleArn",
            description="The Role ARN that Tailscale should supply to AWS when authenticating using role-based authentication. Required if the destinationType is `s3` and `authenticationType` is `rolearn`.",
        ),
    ] = None
    """
    The Role ARN that Tailscale should supply to AWS when authenticating using role-based authentication. Required if the destinationType is `s3` and `authenticationType` is `rolearn`.
    """

    s3external_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3ExternalId"),
        pydantic.Field(
            alias="s3ExternalId",
            description="The AWS external id that Tailscale supplies when authenticating using role-based authentication. Populated if the destinationType is `s3` and `authenticationType` is `rolearn`. This corresponds to the `externalId` field obtained from [tailnet/{tailnet}/aws-external-id](#tag/logging/POST/tailnet/{tailnet}/aws-external-id).",
        ),
    ] = None
    """
    The AWS external id that Tailscale supplies when authenticating using role-based authentication. Populated if the destinationType is `s3` and `authenticationType` is `rolearn`. This corresponds to the `externalId` field obtained from [tailnet/{tailnet}/aws-external-id](#tag/logging/POST/tailnet/{tailnet}/aws-external-id).
    """

    gcs_bucket: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gcsBucket"),
        pydantic.Field(alias="gcsBucket", description="The GCS bucket name. Required if the destinationType is `gcs`."),
    ] = None
    """
    The GCS bucket name. Required if the destinationType is `gcs`.
    """

    gcs_key_prefix: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gcsKeyPrefix"),
        pydantic.Field(
            alias="gcsKeyPrefix", description="An optional GCS key prefix to append to the GCS bucket name."
        ),
    ] = None
    """
    An optional GCS key prefix to append to the GCS bucket name.
    """

    gcs_scopes: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="gcsScopes"),
        pydantic.Field(alias="gcsScopes", description="The GCS scopes needed to be able to write to the GCS bucket."),
    ] = None
    """
    The GCS scopes needed to be able to write to the GCS bucket.
    """

    gcs_credentials: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gcsCredentials"),
        pydantic.Field(
            alias="gcsCredentials",
            description="The JSON workload identity credentials from GCS needed for accessing the GCS account.",
        ),
    ] = None
    """
    The JSON workload identity credentials from GCS needed for accessing the GCS account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
