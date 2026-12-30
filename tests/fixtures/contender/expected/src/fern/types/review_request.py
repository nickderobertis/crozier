

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ReviewRequest(UniversalBaseModel):
    """
    Body for `POST /workspaces/{id}/cv/{cvId}/review`. `baseVersion` is the CV version the client
    is viewing: the (billed) review is rejected (409) if the stored CV changed since, so a stale tab
    never pays for a verdict of a row it isn't showing (matches the export/apply guard).
    """

    base_version: typing_extensions.Annotated[
        int, FieldMetadata(alias="baseVersion"), pydantic.Field(alias="baseVersion")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
