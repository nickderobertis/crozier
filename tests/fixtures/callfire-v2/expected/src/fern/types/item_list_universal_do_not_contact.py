

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .universal_do_not_contact import UniversalDoNotContact


class ItemListUniversalDoNotContact(UniversalBaseModel):
    """
    ~
    """

    items: typing.Optional[typing.List[UniversalDoNotContact]] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
