

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ResearchScienceSearchCatalog(UniversalBaseModel):
    """
    Information on the catalog that this dataset comes from. Next ID: 5
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    catalog description
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    catalog mid
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    catalog name
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    catalog url
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
