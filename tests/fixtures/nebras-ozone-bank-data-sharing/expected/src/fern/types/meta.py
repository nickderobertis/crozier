

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Meta(UniversalBaseModel):
    """
    Metadata relevant to the resource.
    """

    total_pages: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalPages"),
        pydantic.Field(alias="totalPages", description="The number of expected pages for the query."),
    ] = None
    """
    The number of expected pages for the query.
    """

    total_records: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalRecords"),
        pydantic.Field(alias="totalRecords", description="The total number of records in the full set."),
    ] = None
    """
    The total number of records in the full set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
