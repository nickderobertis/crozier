

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ChangeAttribute(UniversalBaseModel):
    class_: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="class"),
        pydantic.Field(alias="class", description="Name of the class to set the element(s) matched by a selector to"),
    ] = None
    """
    Name of the class to set the element(s) matched by a selector to
    """

    hide: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to hide the element(s) matched by a selector
    """

    href: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value of href attribute to add to element(s) matched by a selector
    """

    html: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value of HTML attribute to add to element(s) matched by a selector
    """

    remove: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether or not to remove the element(s) matched by a selector
    """

    src: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value of src attribute to add to element(s) matched by a selector
    """

    style: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value of style attribute to add to element(s) matched by a selector
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    Value of text attribute to add to the element(s) matched by a selector
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
