

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KeyValueSecretContent(UniversalBaseModel):
    """
    Secret representing key-value pairs
    """

    content: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Key-Value pairs stored as the secret content, represented by JSON object
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
