

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1TimestampValue(UniversalBaseModel):
    """
    Timestamp value type.
    """

    text_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="textValue"),
        pydantic.Field(
            alias="textValue",
            description='The string must represent a valid instant in UTC and is parsed using java.time.format.DateTimeFormatter.ISO_INSTANT. e.g. "2013-09-29T18:46:19Z"',
        ),
    ] = None
    """
    The string must represent a valid instant in UTC and is parsed using java.time.format.DateTimeFormatter.ISO_INSTANT. e.g. "2013-09-29T18:46:19Z"
    """

    timestamp_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampValue"),
        pydantic.Field(alias="timestampValue", description="Timestamp value"),
    ] = None
    """
    Timestamp value
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
