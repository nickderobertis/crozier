

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sharing_managed_by import SharingManagedBy
from .sharing_mode import SharingMode


class Sharing(UniversalBaseModel):
    """
    Whether a person may make a read-only link to a conversation they started in the context.
    """

    editable: bool = pydantic.Field()
    """
    Whether the caller may change the setting: never in the personal context, which offers one setting, and as an owner or admin in an organization's.
    """

    managed_by: SharingManagedBy = pydantic.Field()
    """
    `you` in the personal context; `organization` in an organization's.
    """

    mode: SharingMode = pydantic.Field()
    """
    `anyone`: a person shares a conversation they started with anyone who holds the link. `off`: no link is made, and a link made before stops working until sharing is on again. `members` is reserved for sharing with an organization's members alone and is not offered yet. A person's default is `anyone`, an organization's `off`.
    """

    modes: typing.List[str] = pydantic.Field()
    """
    The settings the context offers, narrowest first.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
