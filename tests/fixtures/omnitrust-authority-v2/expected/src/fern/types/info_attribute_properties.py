

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class InfoAttributeProperties(UniversalBaseModel):
    label: str = pydantic.Field()
    """
    Friendly name of the the Attribute
    """

    visible: bool = pydantic.Field()
    """
    Boolean determining if the Attribute is visible and can be displayed, otherwise it should be hidden to the user.
    """

    group: typing.Optional[str] = pydantic.Field(default=None)
    """
    Group of the Attribute, used for the logical grouping of the Attribute
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
