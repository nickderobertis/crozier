

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNsrExperimentalNsrTeamScoringSignal(UniversalBaseModel):
    """
    The versioned signals used by the ExperimentalNsrTeamData proto.
    """

    value_bool: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="valueBool"), pydantic.Field(alias="valueBool")
    ] = None
    value_double: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueDouble"), pydantic.Field(alias="valueDouble")
    ] = None
    value_float: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="valueFloat"), pydantic.Field(alias="valueFloat")
    ] = None
    value_int32: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="valueInt32"), pydantic.Field(alias="valueInt32")
    ] = None
    value_string: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="valueString"), pydantic.Field(alias="valueString")
    ] = None
    value_uint32: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="valueUint32"), pydantic.Field(alias="valueUint32")
    ] = None
    version_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="versionId"), pydantic.Field(alias="versionId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
