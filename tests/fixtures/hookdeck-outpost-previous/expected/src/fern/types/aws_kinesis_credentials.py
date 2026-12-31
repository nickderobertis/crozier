

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AwsKinesisCredentials(UniversalBaseModel):
    key: str = pydantic.Field()
    """
    AWS Access Key ID.
    """

    secret: str = pydantic.Field()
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
