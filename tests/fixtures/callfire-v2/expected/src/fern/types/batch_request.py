

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .recipient import Recipient


class BatchRequest(UniversalBaseModel):
    """
    Request object is used for adding new batch to an existing broadcast
    """

    contact_list_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactListId"),
        pydantic.Field(alias="contactListId", description="An id of existing contact list"),
    ] = None
    """
    An id of existing contact list
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of batch
    """

    recipients: typing.Optional[typing.List[Recipient]] = pydantic.Field(default=None)
    """
    A list of Recipient objects. For each recipient you can set its phone number or existing contact id to use contact which already exists in account
    """

    scrub_duplicates: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="scrubDuplicates"),
        pydantic.Field(alias="scrubDuplicates", description="Removes duplicate recipients from batch if true"),
    ] = None
    """
    Removes duplicate recipients from batch if true
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
