

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.minimal_repository import MinimalRepository


class ListSelectedReposForOrgSecretResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    repositories: typing.Optional[typing.List[MinimalRepository]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
