

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .definitions_link_description_list import DefinitionsLinkDescriptionList
from .dispute_info_list import DisputeInfoList


class DisputeSearch(UniversalBaseModel):
    """
    An array of disputes. Includes links that enable you to navigate through the response.
    """

    items: typing.Optional[DisputeInfoList] = None
    links: typing.Optional[DefinitionsLinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
