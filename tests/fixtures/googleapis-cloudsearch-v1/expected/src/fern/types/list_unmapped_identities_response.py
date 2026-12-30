

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .unmapped_identity import UnmappedIdentity


class ListUnmappedIdentitiesResponse(UniversalBaseModel):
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

    unmapped_identities: typing_extensions.Annotated[
        typing.Optional[typing.List[UnmappedIdentity]],
        FieldMetadata(alias="unmappedIdentities"),
        pydantic.Field(alias="unmappedIdentities"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
