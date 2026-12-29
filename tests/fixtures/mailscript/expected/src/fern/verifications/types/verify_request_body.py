

import typing

from ...types.verify_email_request import VerifyEmailRequest
from ...types.verify_sms_request import VerifySmsRequest

VerifyRequestBody = typing.Union[VerifyEmailRequest, VerifySmsRequest]
