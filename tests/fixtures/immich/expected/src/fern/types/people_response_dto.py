

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .person_response_dto import PersonResponseDto


class PeopleResponseDto(UniversalBaseModel):
    """
    People response
    """

    has_next_page: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasNextPage"),
        pydantic.Field(alias="hasNextPage", description="Whether there are more pages"),
    ] = None
    """
    Whether there are more pages
    """

    hidden: int = pydantic.Field()
    """
    Number of hidden people
    """

    people: typing.List[PersonResponseDto]
    total: int = pydantic.Field()
    """
    Total number of people
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
