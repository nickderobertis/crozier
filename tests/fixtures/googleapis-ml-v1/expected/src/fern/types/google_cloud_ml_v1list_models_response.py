

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_ml_v1model import GoogleCloudMlV1Model


class GoogleCloudMlV1ListModelsResponse(UniversalBaseModel):
    """
    Response message for the ListModels method.
    """

    models: typing.Optional[typing.List[GoogleCloudMlV1Model]] = pydantic.Field(default=None)
    """
    The list of models.
    """

    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="Optional. Pass this token as the `page_token` field of the request for a subsequent call.",
        ),
    ] = None
    """
    Optional. Pass this token as the `page_token` field of the request for a subsequent call.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
