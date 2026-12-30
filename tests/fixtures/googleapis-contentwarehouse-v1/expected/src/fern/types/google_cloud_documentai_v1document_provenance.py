

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_cloud_documentai_v1document_provenance_parent import GoogleCloudDocumentaiV1DocumentProvenanceParent
from .google_cloud_documentai_v1document_provenance_type import GoogleCloudDocumentaiV1DocumentProvenanceType


class GoogleCloudDocumentaiV1DocumentProvenance(UniversalBaseModel):
    """
    Structure to identify provenance relationships between annotations in different revisions.
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The Id of this operation. Needs to be unique within the scope of the revision.
    """

    parents: typing.Optional[typing.List[GoogleCloudDocumentaiV1DocumentProvenanceParent]] = pydantic.Field(
        default=None
    )
    """
    References to the original elements that are replaced.
    """

    revision: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of the revision that produced this element.
    """

    type: typing.Optional[GoogleCloudDocumentaiV1DocumentProvenanceType] = pydantic.Field(default=None)
    """
    The type of provenance operation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
