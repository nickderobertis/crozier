

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefAnnotatedCategoryInfo(UniversalBaseModel):
    """
    Information about a category annotation on a name.
    """

    debug_string: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="debugString"),
        pydantic.Field(alias="debugString", description="A debug string for the category."),
    ] = None
    """
    A debug string for the category.
    """

    mid: typing.Optional[str] = pydantic.Field(default=None)
    """
    The mid of the entity representing the category.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
