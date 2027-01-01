

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .owner_type import OwnerType
from .provider_type import ProviderType


class Repository(UniversalBaseModel):
    id: str
    full_name: str
    git_provider: ProviderType
    is_public: bool
    stargazers_count: typing.Optional[int] = None
    link_header: typing.Optional[str] = None
    pushed_at: typing.Optional[str] = None
    owner_type: typing.Optional[OwnerType] = None
    main_branch: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
