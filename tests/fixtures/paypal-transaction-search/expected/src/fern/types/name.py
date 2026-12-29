

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Name(UniversalBaseModel):
    """
    The name of the party.
    """

    prefix: typing.Optional[str] = pydantic.Field(default=None)
    """
    The prefix, or title, to the party's name.
    """

    given_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    When the party is a person, the party's given, or first, name.
    """

    surname: typing.Optional[str] = pydantic.Field(default=None)
    """
    When the party is a person, the party's surname or family name. Also known as the last name. Required when the party is a person. Use also to store multiple surnames including the matronymic, or mother's, surname.
    """

    middle_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    When the party is a person, the party's middle name. Use also to store multiple middle names including the patronymic, or father's, middle name.
    """

    suffix: typing.Optional[str] = pydantic.Field(default=None)
    """
    The suffix for the party's name.
    """

    alternate_full_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    DEPRECATED. The party's alternate name. Can be a business name, nickname, or any other name that cannot be split into first, last name. Required when the party is a business.
    """

    full_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    When the party is a person, the party's full name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
