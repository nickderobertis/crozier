

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class List1A(UniversalBaseModel):
    """
    A list at the top level (single)
    """

    list_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="list-id"),
        pydantic.Field(alias="list-id", description="unique identifier for the list1a"),
    ]
    """
    unique identifier for the list1a
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    reference to the name entry in list2a
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
