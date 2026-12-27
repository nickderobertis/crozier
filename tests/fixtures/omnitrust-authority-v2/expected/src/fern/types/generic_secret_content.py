

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GenericSecretContent(UniversalBaseModel):
    """
    Secret representing generic content represented as string
    """

    content: str = pydantic.Field()
    """
    Generic secret content represented as string. In case secret content is binary data, it should be encoded as BASE64 string.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
