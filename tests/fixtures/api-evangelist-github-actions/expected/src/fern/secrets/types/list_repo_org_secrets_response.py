

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.actions_secret import ActionsSecret


class ListRepoOrgSecretsResponse(UniversalBaseModel):
    total_count: typing.Optional[int] = None
    secrets: typing.Optional[typing.List[ActionsSecret]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
