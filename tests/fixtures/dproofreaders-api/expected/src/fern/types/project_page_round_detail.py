

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProjectPageRoundDetail(UniversalBaseModel):
    pageround: typing.Optional[str] = None
    page_size: int = pydantic.Field()
    """
    Page size in bytes
    """

    is_diff: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Is there a diff between this and the prior round
    """

    user_page_tally: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of pages proofer has proofed in this round
    """

    wordcheck_ran: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Was WordCheck run on the page
    """

    last_modified: typing.Optional[str] = None
    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    This field will not be included if the requestor is not authorized to see it
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
