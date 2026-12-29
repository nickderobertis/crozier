

import typing

from ...types.file_upload_info_from_url import FileUploadInfoFromUrl
from ...types.from_url_upload_response_schema import FromUrlUploadResponseSchema

FromUrlUploadResponse = typing.Union[FromUrlUploadResponseSchema, FileUploadInfoFromUrl]
