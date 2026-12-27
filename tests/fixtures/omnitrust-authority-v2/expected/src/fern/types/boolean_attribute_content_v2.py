

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class BooleanAttributeContentV2(UniversalBaseModel):
    """
    Boolean attribute content to store true/false values
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    ContentV2 Reference
    """

    data: bool = pydantic.Field()
    """
    Boolean attribute value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
