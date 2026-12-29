

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KitdefV1RenameKitRequest(UniversalBaseModel):
    code: str = pydantic.Field()
    """
    Upsert key of the kit to rename.
    """

    title: str = pydantic.Field()
    """
    New display title.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
