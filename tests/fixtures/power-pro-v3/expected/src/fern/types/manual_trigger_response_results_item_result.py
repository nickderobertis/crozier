

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ManualTriggerResponseResultsItemResult(UniversalBaseModel):
    previous_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="previousValue"), pydantic.Field(alias="previousValue")
    ] = None
    new_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="newValue"), pydantic.Field(alias="newValue")
    ] = None
    delta: typing.Optional[float] = None
    max_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="maxType"), pydantic.Field(alias="maxType")
    ] = None
    applied_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="appliedAt"), pydantic.Field(alias="appliedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
