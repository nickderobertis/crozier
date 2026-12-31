

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .action import Action
from .bundle_output import BundleOutput
from .bundle_schema_version import BundleSchemaVersion
from .credential import Credential
from .definition import Definition
from .image import Image
from .invocation_image import InvocationImage
from .maintainer import Maintainer
from .parameter import Parameter


class Bundle(UniversalBaseModel):
    """
    Cloud Native Application Bundle Descriptor (CNAB v1)
    """

    schema_version: typing_extensions.Annotated[
        BundleSchemaVersion,
        FieldMetadata(alias="schemaVersion"),
        pydantic.Field(alias="schemaVersion", description="The version of the CNAB specification"),
    ]
    """
    The version of the CNAB specification
    """

    name: str = pydantic.Field()
    """
    The name of this bundle
    """

    version: str = pydantic.Field()
    """
    A SemVer2 version for this bundle
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A description of this bundle, intended for users
    """

    keywords: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of keywords describing the bundle
    """

    maintainers: typing.Optional[typing.List[Maintainer]] = pydantic.Field(default=None)
    """
    A list of parties responsible for this bundle
    """

    license: typing.Optional[str] = pydantic.Field(default=None)
    """
    The SPDX license code or proprietary license name
    """

    invocation_images: typing_extensions.Annotated[
        typing.List[InvocationImage],
        FieldMetadata(alias="invocationImages"),
        pydantic.Field(alias="invocationImages", description="The array of invocation image definitions"),
    ]
    """
    The array of invocation image definitions
    """

    images: typing.Optional[typing.Dict[str, Image]] = pydantic.Field(default=None)
    """
    Images used by this bundle
    """

    credentials: typing.Optional[typing.Dict[str, Credential]] = pydantic.Field(default=None)
    """
    Credentials to be injected into the invocation image
    """

    parameters: typing.Optional[typing.Dict[str, Parameter]] = pydantic.Field(default=None)
    """
    Parameters that can be injected into the invocation image
    """

    definitions: typing.Optional[typing.Dict[str, Definition]] = pydantic.Field(default=None)
    """
    JSON Schema definitions for parameters and outputs
    """

    outputs: typing.Optional[typing.Dict[str, BundleOutput]] = pydantic.Field(default=None)
    """
    Values produced by executing the invocation image
    """

    actions: typing.Optional[typing.Dict[str, Action]] = pydantic.Field(default=None)
    """
    Custom actions that can be triggered on this bundle
    """

    required_extensions: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="requiredExtensions"),
        pydantic.Field(alias="requiredExtensions", description="Extensions required for this bundle"),
    ] = None
    """
    Extensions required for this bundle
    """

    custom: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Reserved for custom extensions
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
