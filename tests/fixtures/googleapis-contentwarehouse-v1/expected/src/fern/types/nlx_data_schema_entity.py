

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class NlxDataSchemaEntity(UniversalBaseModel):
    """
    An entity, which may occur multiple times in the text.
    """

    gender: typing.Optional[str] = pydantic.Field(default=None)
    """
    Entity gender. Default label set is 'masculine', 'feminine', or 'neuter'. (Perhaps in the future we can split 'neuter' into 'inanimate', 'unknown', and 'non-binary'.)
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    Machine identifier, such as those from the Freebase database (or similar entity database).
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free-form entity name.
    """

    type: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Entity type, typically something like person/location/organization. The schema for types is not specified. If this entity has a MID, use the mid field instead or in conjunction with the type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
