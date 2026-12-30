

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1synonym_set import GoogleCloudContentwarehouseV1SynonymSet


class GoogleCloudContentwarehouseV1ListSynonymSetsResponse(UniversalBaseModel):
    """
    Response message for SynonymSetService.ListSynonymSets.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="A page token, received from a previous `ListSynonymSets` call. Provide this to retrieve the subsequent page.",
        ),
    ] = None
    """
    A page token, received from a previous `ListSynonymSets` call. Provide this to retrieve the subsequent page.
    """

    synonym_sets: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1SynonymSet]],
        FieldMetadata(alias="synonymSets"),
        pydantic.Field(alias="synonymSets", description="The synonymSets from the specified parent."),
    ] = None
    """
    The synonymSets from the specified parent.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
