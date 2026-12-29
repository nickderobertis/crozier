

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .recording_request_storage import RecordingRequestStorage


class RecordingRequest(UniversalBaseModel):
    storage: RecordingRequestStorage = pydantic.Field()
    """
    "file" (default) — local disk, "s3" — upload to S3 after recording stops, "gcs" — upload to Google Cloud Storage via the native GCS API (Application Default Credentials / Workload Identity)
    """

    multi_channel: bool = pydantic.Field()
    """
    When true, record each participant to a separate mono WAV file in addition to the full mix. Only applies to room recordings.
    """

    s3bucket: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="s3_bucket"),
        pydantic.Field(
            alias="s3_bucket",
            description="S3 bucket name. Overrides S3_BUCKET env var. Required if env var is not set.",
        ),
    ]
    """
    S3 bucket name. Overrides S3_BUCKET env var. Required if env var is not set.
    """

    s3region: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="s3_region"),
        pydantic.Field(alias="s3_region", description="AWS region. Overrides S3_REGION env var. Default us-east-1."),
    ]
    """
    AWS region. Overrides S3_REGION env var. Default us-east-1.
    """

    s3endpoint: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="s3_endpoint"),
        pydantic.Field(
            alias="s3_endpoint", description="Custom S3 endpoint (MinIO, etc.). Overrides S3_ENDPOINT env var."
        ),
    ]
    """
    Custom S3 endpoint (MinIO, etc.). Overrides S3_ENDPOINT env var.
    """

    s3prefix: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="s3_prefix"),
        pydantic.Field(alias="s3_prefix", description="Key prefix (e.g. recordings/). Overrides S3_PREFIX env var."),
    ]
    """
    Key prefix (e.g. recordings/). Overrides S3_PREFIX env var.
    """

    s3access_key: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="s3_access_key"),
        pydantic.Field(alias="s3_access_key", description="AWS access key ID. Overrides default credential chain."),
    ]
    """
    AWS access key ID. Overrides default credential chain.
    """

    s3secret_key: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="s3_secret_key"),
        pydantic.Field(
            alias="s3_secret_key", description="AWS secret access key. Must be set together with s3_access_key."
        ),
    ]
    """
    AWS secret access key. Must be set together with s3_access_key.
    """

    gcs_bucket: str = pydantic.Field()
    """
    GCS bucket name. Overrides GCS_BUCKET env var. Required if env var is not set when storage=gcs.
    """

    gcs_object_name_prefix: str = pydantic.Field()
    """
    Object name prefix (e.g. recordings or recordings/). Overrides GCS_OBJECT_NAME_PREFIX env var. A trailing slash is added automatically when missing.
    """

    filename: str = pydantic.Field()
    """
    Optional output basename for the WAV file. A .wav suffix is added when missing. Must be a single path segment (no directories). Dots inside the name are preserved (only a trailing .wav is treated as the extension). Rejected with 409 if the file already exists or another recording is using the same name. When omitted, a timestamped name is generated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
