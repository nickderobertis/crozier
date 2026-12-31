

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AwsKinesisCredentialsUpdate(UniversalBaseModel):
    """
    Partial AWS Kinesis credentials for PATCH updates (RFC 7396 merge-patch).
    """

    key: typing.Optional[str] = pydantic.Field(default=None)
    """
    AWS Access Key ID.
    """

    secret: typing.Optional[str] = pydantic.Field(default=None)
    """
    AWS Secret Access Key.
    """

    session: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional AWS Session Token (for temporary credentials).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
