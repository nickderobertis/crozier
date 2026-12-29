

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SavedSearchWithIncludes(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the saved search
    """

    name: str = pydantic.Field()
    """
    Name of the saved search
    """

    filter: typing.Dict[str, typing.Any] = pydantic.Field()
    """
    Search filter criteria
    """

    owner_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="ownerId"), pydantic.Field(alias="ownerId", description="ID of the search owner")
    ]
    """
    ID of the search owner
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
