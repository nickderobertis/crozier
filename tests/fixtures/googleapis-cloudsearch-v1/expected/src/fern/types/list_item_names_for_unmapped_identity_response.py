

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ListItemNamesForUnmappedIdentityResponse(UniversalBaseModel):
    item_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="itemNames"), pydantic.Field(alias="itemNames")
    ] = None
    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="Token to retrieve the next page of results, or empty if there are no more results in the list.",
        ),
    ] = None
    """
    Token to retrieve the next page of results, or empty if there are no more results in the list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
