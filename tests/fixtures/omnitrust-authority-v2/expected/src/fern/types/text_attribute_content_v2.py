

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TextAttributeContentV2(UniversalBaseModel):
    """
    Text attribute content used to store longer formatted strings
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    ContentV2 Reference
    """

    data: str = pydantic.Field()
    """
    Text attribute value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
