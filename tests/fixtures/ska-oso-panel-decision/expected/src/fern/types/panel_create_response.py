

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PanelCreateResponse(UniversalBaseModel):
    """
    Schema for response after creating a panel based on
    science categories and automatically assigning submitted proposals.
    """

    panel_id: str
    name: str
    proposal_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
