

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .shared_owner import SharedOwner
from .shared_shared_by import SharedSharedBy


class Shared(UniversalBaseModel):
    owner: typing.Optional[SharedOwner] = pydantic.Field(default=None)
    """
    The identity of the owner of the shared item. Read-only
    """

    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    scope: typing.Optional[str] = pydantic.Field(default=None)
    """
    Indicates the scope of how the item is shared. The possible values are: anonymous, organization, or users. Read-only
    """

    shared_by: typing_extensions.Annotated[
        typing.Optional[SharedSharedBy],
        FieldMetadata(alias="sharedBy"),
        pydantic.Field(alias="sharedBy", description="The identity of the user who shared the item. Read-only"),
    ] = None
    """
    The identity of the user who shared the item. Read-only
    """

    shared_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="sharedDateTime"),
        pydantic.Field(alias="sharedDateTime", description="The UTC date and time when the item was shared. Read-only"),
    ] = None
    """
    The UTC date and time when the item was shared. Read-only
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
