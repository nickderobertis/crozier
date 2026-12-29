

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .principal_group_item_domain import PrincipalGroupItemDomain
from .principal_group_item_kind import PrincipalGroupItemKind


class PrincipalGroupItem(UniversalBaseModel):
    built_in: bool
    computed_condition: typing.Optional[str] = None
    description: typing.Optional[str] = None
    display_name: str
    domain: PrincipalGroupItemDomain
    grant_count: int
    id: str
    inserted_at: str
    kind: PrincipalGroupItemKind
    member_count: int
    name: str
    updated_at: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
