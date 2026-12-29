

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .change import Change


class Action(UniversalBaseModel):
    changes: typing.Optional[typing.List[Change]] = pydantic.Field(default=None)
    """
    The list of changes to apply to the Page. If 'dependencies' is supplied in a Change within 'changes', each ID in 'dependencies' must also be in 'changes'.
    """

    page_id: int = pydantic.Field()
    """
    The ID of the Page to apply changes to
    """

    share_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    The share link for the provided Variation and Page combination
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
