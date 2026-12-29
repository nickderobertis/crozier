

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PanelCreateRequest(UniversalBaseModel):
    """
    Schema for creating a new panel.
    """

    name: str
    sci_reviewers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of reviewer entries.
    """

    tech_reviewers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of reviewer entries.
    """

    proposals: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    List of proposal entries.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
