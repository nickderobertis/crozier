

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .goodoc_ordinal_implicit import GoodocOrdinalImplicit
from .goodoc_ordinal_section_value_type import GoodocOrdinalSectionValueType
from .goodoc_ordinal_value_delta import GoodocOrdinalValueDelta
from .goodoc_ordinal_value_type import GoodocOrdinalValueType


class GoodocOrdinal(UniversalBaseModel):
    """
    An Ordinal message represents a single ordinal component of a page number. It encodes the printed or inferred numbering style (Roman, ASCII, etc.) and the ordinal value of the component. An optional set of variable is defined in order to express a sectioned ordinal. A sectioned ordinal may appear in certain page numbering styles, for example "12-1" where "12" identifies a chapter and "1" identifies the page within it. This case will be encoded with value 1 and section_value 12 both of type ASCII.
    """

    implicit: typing.Optional[GoodocOrdinalImplicit] = None
    section_string_value: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sectionStringValue"), pydantic.Field(alias="sectionStringValue")
    ] = None
    section_value: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="sectionValue"), pydantic.Field(alias="sectionValue")
    ] = None
    section_value_type: typing_extensions.Annotated[
        typing.Optional[GoodocOrdinalSectionValueType],
        FieldMetadata(alias="sectionValueType"),
        pydantic.Field(
            alias="sectionValueType",
            description="The following vars describe the section component of an ordinal (if exists). They are used to express situation where a page number has a section component, usually denoating the chapter number. For example pages 5-14, 5-15 will both have the common section 5. (If exists). The semantcis of the section variables correspond to that of the primary part of the ordinal. (Described above).",
        ),
    ] = None
    """
    The following vars describe the section component of an ordinal (if exists). They are used to express situation where a page number has a section component, usually denoating the chapter number. For example pages 5-14, 5-15 will both have the common section 5. (If exists). The semantcis of the section variables correspond to that of the primary part of the ordinal. (Described above).
    """

    string_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stringValue"),
        pydantic.Field(alias="stringValue", description="The string page value."),
    ] = None
    """
    The string page value.
    """

    value: typing.Optional[int] = pydantic.Field(default=None)
    """
    The numeric page value.
    """

    value_delta: typing_extensions.Annotated[
        typing.Optional[GoodocOrdinalValueDelta],
        FieldMetadata(alias="valueDelta"),
        pydantic.Field(alias="valueDelta", description="The delta in which the value increases between pages."),
    ] = None
    """
    The delta in which the value increases between pages.
    """

    value_type: typing_extensions.Annotated[
        typing.Optional[GoodocOrdinalValueType],
        FieldMetadata(alias="valueType"),
        pydantic.Field(alias="valueType", description="A value type from the Type enum above."),
    ] = None
    """
    A value type from the Type enum above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
