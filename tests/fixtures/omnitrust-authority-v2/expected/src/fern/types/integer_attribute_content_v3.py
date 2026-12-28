

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class IntegerAttributeContentV3(UniversalBaseModel):
    """
    Integer attribute content for integer numbers
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    Content Reference
    """

    data: int = pydantic.Field()
    """
    Integer attribute value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
