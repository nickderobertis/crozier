

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .publication_facet_checked_out_by import PublicationFacetCheckedOutBy


class PublicationFacet(UniversalBaseModel):
    version_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionId"),
        pydantic.Field(
            alias="versionId",
            description="The unique identifier for the version that is visible to the current caller. Read-only",
        ),
    ] = None
    """
    The unique identifier for the version that is visible to the current caller. Read-only
    """

    level: typing.Optional[str] = pydantic.Field(default=None)
    """
    The state of publication for this document. Either published or checkout. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    checked_out_by: typing_extensions.Annotated[
        typing.Optional[PublicationFacetCheckedOutBy],
        FieldMetadata(alias="checkedOutBy"),
        pydantic.Field(alias="checkedOutBy", description="The user who checked out the file"),
    ] = None
    """
    The user who checked out the file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
