

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .accepted_thread import AcceptedThread


class ApplyFeedbackRequest(UniversalBaseModel):
    """
    Body for `POST /workspaces/{id}/cv/{cvId}/apply` — the accepted **bullet**-anchored threads
    to apply as Corrector rewrites. (Named `ApplyFeedbackRequest`; `ApplyRequest` is the tracker's
    job-application action.) `baseVersion` is the CV version the client was viewing — the (billed)
    correction is rejected 409 if the stored CV changed since, like the edit/review/export guard.
    """

    base_version: typing_extensions.Annotated[
        int, FieldMetadata(alias="baseVersion"), pydantic.Field(alias="baseVersion")
    ]
    threads: typing.Optional[typing.List[AcceptedThread]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
