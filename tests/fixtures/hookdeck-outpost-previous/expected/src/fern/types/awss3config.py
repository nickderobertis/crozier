

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Awss3Config(UniversalBaseModel):
    bucket: str = pydantic.Field()
    """
    The name of your AWS S3 bucket.
    """

    region: str = pydantic.Field()
    """
    The AWS region where your bucket is located.
    """

    key_template: typing.Optional[str] = pydantic.Field(default=None)
    """
    JMESPath expression for generating S3 object keys. Default is join('', [time.rfc3339_nano, '_', metadata."event-id", '.json']).
    """

    storage_class: typing.Optional[str] = pydantic.Field(default=None)
    """
    The storage class for the S3 objects (e.g., STANDARD, INTELLIGENT_TIERING, GLACIER, etc.). Defaults to "STANDARD".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
