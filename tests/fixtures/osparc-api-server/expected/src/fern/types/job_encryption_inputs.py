

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .file_id_str import FileIdStr
from .root_key_str import RootKeyStr


class JobEncryptionInputs(UniversalBaseModel):
    """
    Optional encryption context supplied at job-start time.
    """

    root_key: RootKeyStr
    input_port_to_file_id: typing.Optional[typing.Dict[str, FileIdStr]] = pydantic.Field(default=None)
    """
    Maps each encrypted input port key to the file_id used to derive its key
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
