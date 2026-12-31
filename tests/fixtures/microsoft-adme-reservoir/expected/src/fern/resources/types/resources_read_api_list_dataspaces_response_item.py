

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class ResourcesReadApiListDataspacesResponseItem(UniversalBaseModel):
    custom_data: typing_extensions.Annotated[
        typing.Dict[str, str],
        FieldMetadata(alias="customData"),
        pydantic.Field(alias="customData", description="Extra meta data associated to dataspace"),
    ]
    """
    Extra meta data associated to dataspace
    """

    path: str
    store_created: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="storeCreated"), pydantic.Field(alias="storeCreated")
    ]
    store_last_write: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="storeLastWrite"), pydantic.Field(alias="storeLastWrite")
    ]
    uri: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
