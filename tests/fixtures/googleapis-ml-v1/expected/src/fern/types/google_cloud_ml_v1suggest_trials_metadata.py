

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudMlV1SuggestTrialsMetadata(UniversalBaseModel):
    """
    Metadata field of a google.longrunning.Operation associated with a SuggestTrialsRequest.
    """

    client_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="clientId"),
        pydantic.Field(alias="clientId", description="The identifier of the client that is requesting the suggestion."),
    ] = None
    """
    The identifier of the client that is requesting the suggestion.
    """

    create_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createTime"),
        pydantic.Field(alias="createTime", description="The time operation was submitted."),
    ] = None
    """
    The time operation was submitted.
    """

    study: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the study that the trial belongs to.
    """

    suggestion_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="suggestionCount"),
        pydantic.Field(alias="suggestionCount", description="The number of suggestions requested."),
    ] = None
    """
    The number of suggestions requested.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
