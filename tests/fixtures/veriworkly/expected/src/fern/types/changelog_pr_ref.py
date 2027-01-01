

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .changelog_pr_ref_author import ChangelogPrRefAuthor


class ChangelogPrRef(UniversalBaseModel):
    """
    A pull request referenced by a changelog entry, resolved from the GitHub release body.
    """

    number: int
    title: str
    url: typing.Optional[str] = None
    author: typing.Optional[ChangelogPrRefAuthor] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
