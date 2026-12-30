

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .displayed_property import DisplayedProperty


class Metaline(UniversalBaseModel):
    """
    A metaline is a list of properties that are displayed along with the search result to provide context.
    """

    properties: typing.Optional[typing.List[DisplayedProperty]] = pydantic.Field(default=None)
    """
    The list of displayed properties for the metaline. The maximum number of properties is 5.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
