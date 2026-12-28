

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .attribute_content_type import AttributeContentType
from .attribute_type import AttributeType
from .attribute_value_target import AttributeValueTarget


class AttributeCallbackMapping(UniversalBaseModel):
    from_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="from"),
        pydantic.Field(
            alias="from",
            description="Name of the attribute whose value is to be used as value of path variable or request param or body field.It is optional and must be set only if value is not set.",
        ),
    ] = None
    """
    Name of the attribute whose value is to be used as value of path variable or request param or body field.It is optional and must be set only if value is not set.
    """

    attribute_type: typing_extensions.Annotated[
        typing.Optional[AttributeType],
        FieldMetadata(alias="attributeType"),
        pydantic.Field(
            alias="attributeType",
            description="Type of the attribute. It is optional and must be set only if special behaviour is needed.",
        ),
    ] = None
    """
    Type of the attribute. It is optional and must be set only if special behaviour is needed.
    """

    attribute_content_type: typing_extensions.Annotated[
        typing.Optional[AttributeContentType],
        FieldMetadata(alias="attributeContentType"),
        pydantic.Field(alias="attributeContentType", description="Type of the attribute content. "),
    ] = None
    """
    Type of the attribute content. 
    """

    to: str = pydantic.Field()
    """
    Name of the path variable or request param or body field which is to be used to assign value of attribute
    """

    targets: typing.List[AttributeValueTarget] = pydantic.Field()
    """
    Set of targets for propagating value.
    """

    value: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    Static value to be propagated to targets. It is optional and is set only if the value is known at attribute creation time.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
