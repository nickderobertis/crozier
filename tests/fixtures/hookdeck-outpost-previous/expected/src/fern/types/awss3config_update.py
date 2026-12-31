

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Awss3ConfigUpdate(UniversalBaseModel):
    """
    Partial AWS S3 config for PATCH updates (RFC 7396 merge-patch).
    """

    bucket: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of your AWS S3 bucket.
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    The AWS region where your bucket is located.
    """

    key_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    JMESPath expression for generating S3 object keys.
    """

    storage_class: typing.Optional[str] = pydantic.Field(default=None)
    """
    The storage class for the S3 objects.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
