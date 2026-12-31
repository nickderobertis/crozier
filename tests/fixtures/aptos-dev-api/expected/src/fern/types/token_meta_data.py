

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .meta_content import MetaContent
from .token_meta_attribute import TokenMetaAttribute


class TokenMetaData(UniversalBaseModel):
    collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    the name of the collection
    """

    name: str = pydantic.Field()
    """
    Name of the NFT item
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description of the NFT item
    """

    attributes: typing.List[TokenMetaAttribute] = pydantic.Field()
    """
    Attributes of the NFT item
    """

    content: typing.List[MetaContent] = pydantic.Field()
    """
    NFT content information
    """

    raw: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
