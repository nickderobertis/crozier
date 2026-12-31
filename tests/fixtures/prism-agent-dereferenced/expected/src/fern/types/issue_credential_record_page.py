

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .issue_credential_record import IssueCredentialRecord


class IssueCredentialRecordPage(UniversalBaseModel):
    self_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="self"),
        pydantic.Field(alias="self", description="A string field containing the URL of the current API endpoint"),
    ]
    """
    A string field containing the URL of the current API endpoint
    """

    kind: str = pydantic.Field()
    """
    A string field containing the URL of the current API endpoint
    """

    page_of: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="pageOf"),
        pydantic.Field(
            alias="pageOf",
            description="A string field indicating the type of resource that the contents field contains",
        ),
    ]
    """
    A string field indicating the type of resource that the contents field contains
    """

    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional string field containing the URL of the next page of results. If the API response does not contain any more pages, this field should be set to None.
    """

    previous: typing.Optional[str] = pydantic.Field(default=None)
    """
    An optional string field containing the URL of the previous page of results. If the API response is the first page of results, this field should be set to None.
    """

    contents: typing.Optional[typing.List[IssueCredentialRecord]] = pydantic.Field(default=None)
    """
    A sequence of IssueCredentialRecord objects representing the list of credential records that the API response contains
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
