

import typing

from .authcapturecurrencymismatch import Authcapturecurrencymismatch
from .authorizationalreadycaptured import Authorizationalreadycaptured
from .authorizationdenied import Authorizationdenied
from .authorizationexpired import Authorizationexpired
from .authorizationvoided import Authorizationvoided
from .cannotbezeroornegative import Cannotbezeroornegative
from .decimalprecision import Decimalprecision
from .decimalsnotsupported import Decimalsnotsupported
from .duplicateinvoiceid import Duplicateinvoiceid
from .invalidcurrencycode import Invalidcurrencycode
from .maxcaptureamountexceeded import Maxcaptureamountexceeded
from .maxcapturecountexceeded import Maxcapturecountexceeded
from .payeeaccountlockedorclosed import Payeeaccountlockedorclosed
from .payeeaccountrestricted import Payeeaccountrestricted
from .payeraccountlockedorclosed import Payeraccountlockedorclosed
from .payercannotpay import Payercannotpay
from .transactionrefused import Transactionrefused
from .transactionrefused1 import Transactionrefused1

FourHundredTwentyTwoDetails = typing.Union[
    Invalidcurrencycode,
    Cannotbezeroornegative,
    Decimalprecision,
    Decimalsnotsupported,
    Transactionrefused,
    Authorizationvoided,
    Maxcapturecountexceeded,
    Duplicateinvoiceid,
    Authcapturecurrencymismatch,
    Payercannotpay,
    Authorizationdenied,
    Authorizationexpired,
    Authorizationalreadycaptured,
    Maxcaptureamountexceeded,
    Transactionrefused1,
    Payeeaccountlockedorclosed,
    Payeraccountlockedorclosed,
    Payeeaccountrestricted,
]
