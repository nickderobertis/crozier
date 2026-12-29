

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExperimentalFields(UniversalBaseModel):
    kubernetes_swap: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="kubernetesSwap"),
        pydantic.Field(
            alias="kubernetesSwap",
            description="Allows the job to use swap space equal to the amount of memory assigned. For example, a job with 128 MB of memory would also be allowed to use 128 MB of swap memory (disk)",
        ),
    ] = None
    """
    Allows the job to use swap space equal to the amount of memory assigned. For example, a job with 128 MB of memory would also be allowed to use 128 MB of swap memory (disk)
    """

    cloud_file_systems: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="cloudFileSystems"), pydantic.Field(alias="cloudFileSystems")
    ] = None
    rescale_files_rdf_agent: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="rescaleFilesRDFAgent"), pydantic.Field(alias="rescaleFilesRDFAgent")
    ] = None
    privileged_mode: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="privilegedMode"), pydantic.Field(alias="privilegedMode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
