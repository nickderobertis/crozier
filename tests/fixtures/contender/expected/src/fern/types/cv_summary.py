

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CvSummary(UniversalBaseModel):
    """
    A lightweight row for the dashboard CV list — enough to label, badge, and open a CV without
    shipping the whole `{master, cv}` bundle. `needsSignoff` is derived from the CV; `jobTitle` /
    `company` come from the separate `cv_labels` row (None for a keyless draft). The timestamps are
    the stored-row times, not anything inside `cv`.
    """

    company: typing.Optional[str] = None
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    id: str
    job_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobTitle"), pydantic.Field(alias="jobTitle")
    ] = None
    needs_signoff: typing_extensions.Annotated[
        bool, FieldMetadata(alias="needsSignoff"), pydantic.Field(alias="needsSignoff")
    ]
    summary: str
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
