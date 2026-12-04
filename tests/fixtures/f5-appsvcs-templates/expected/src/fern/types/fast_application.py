

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .links_definition import LinksDefinition
from .object_definition import ObjectDefinition
from .parameters_definition import ParametersDefinition


class FastApplication(UniversalBaseModel):
    """
    FAST Application.
    """

    template: str = pydantic.Field()
    """
    must be valid Template in the system
    """

    set_hash: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="setHash"),
        pydantic.Field(alias="setHash", description="the hash of the Template Set used to deploy this Application"),
    ] = None
    """
    the hash of the Template Set used to deploy this Application
    """

    view: typing.Optional[ParametersDefinition] = None
    template_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="templateType"),
        pydantic.Field(alias="templateType", description="Template type, e.g., local, GitHub or GitLab"),
    ] = None
    """
    Template type, e.g., local, GitHub or GitLab
    """

    last_modified: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastModified"),
        pydantic.Field(alias="lastModified", description="timestamp of when the Application was last modified"),
    ] = None
    """
    timestamp of when the Application was last modified
    """

    ipam_addrs: typing_extensions.Annotated[
        typing.Optional[ObjectDefinition], FieldMetadata(alias="ipamAddrs"), pydantic.Field(alias="ipamAddrs")
    ] = None
    tenant: str = pydantic.Field()
    """
    the tenant the Application belongs to
    """

    name: str = pydantic.Field()
    """
    the name of the Application
    """

    links: typing_extensions.Annotated[
        typing.Optional[LinksDefinition], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
