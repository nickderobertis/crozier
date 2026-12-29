

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoutingRowUpdate(UniversalBaseModel):
    listener_role: str = pydantic.Field()
    """
    The role whose row is being replaced.
    """

    sources: typing.List[str] = pydantic.Field()
    """
    New list of allowed source roles for this listener role. Pass null to clear the row (full mesh).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
