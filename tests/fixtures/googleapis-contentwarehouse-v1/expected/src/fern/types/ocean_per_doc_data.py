

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class OceanPerDocData(UniversalBaseModel):
    """
    Per-doc data in the Ocean index. Ocean indexing details are in https://www/eng/designdocs/scanning/ocean-indexing.html
    """

    flags: typing.Optional[str] = pydantic.Field(default=None)
    """
    rights, mask-availability, porn, etc.
    """

    num_pages: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numPages"), pydantic.Field(alias="numPages")
    ] = None
    page_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="pageNumber"),
        pydantic.Field(alias="pageNumber", description="1-based"),
    ] = None
    """
    1-based
    """

    pageid: typing.Optional[int] = None
    volumeid: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
