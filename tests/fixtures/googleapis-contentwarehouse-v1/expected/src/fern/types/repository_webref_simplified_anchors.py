

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .repository_webref_simplified_anchor import RepositoryWebrefSimplifiedAnchor


class RepositoryWebrefSimplifiedAnchors(UniversalBaseModel):
    anchor: typing.Optional[typing.List[RepositoryWebrefSimplifiedAnchor]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
