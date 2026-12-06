

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ItemAssetsValue(UniversalBaseModel):
    href: str = pydantic.Field()
    """
    Link to the asset object
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Displayed title
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Multi-line description to explain the asset.
    
    [CommonMark 0.29](http://commonmark.org/) syntax MAY be used for rich text representation.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Media type of the asset
    """

    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Purposes of the asset
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
