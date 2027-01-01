

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BaseDeltaFunctionResponse(UniversalBaseModel):
    odata_delta_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.deltaLink"), pydantic.Field(alias="@odata.deltaLink")
    ] = None
    odata_next_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.nextLink"), pydantic.Field(alias="@odata.nextLink")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
