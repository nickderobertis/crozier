

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StoreInfo(UniversalBaseModel):
    """
    The store information.
    """

    store_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of a store for a merchant in the system of record.
    """

    terminal_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The terminal ID for the checkout stand in a merchant store.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
