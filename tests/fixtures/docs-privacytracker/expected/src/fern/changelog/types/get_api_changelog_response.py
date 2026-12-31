

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.changelog_row import ChangelogRow


class GetApiChangelogResponse(UniversalBaseModel):
    rows: typing.List[ChangelogRow]
    total: int = pydantic.Field()
    """
    Matching entries before `offset` and `limit` were
    applied, within the snapshots the feed read.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
