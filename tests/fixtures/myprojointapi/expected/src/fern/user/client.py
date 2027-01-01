

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.specialty import Specialty
from .raw_client import AsyncRawUserClient, RawUserClient
from .types.a3d0997507d30b809dddae561603021c_request_gender import A3D0997507D30B809Dddae561603021CRequestGender
from .types.a3d0997507d30b809dddae561603021c_response import A3D0997507D30B809Dddae561603021CResponse
from .types.aa993c0c10bb692fa7fa6f326ce2cbb4response import Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response
from .types.d8a40967986d4ecaaa24c601e38f6c16response import D8A40967986D4Ecaaa24C601E38F6C16Response
from .types.nine_hundred_three_f2e0df1a8857bee538fc055417f0request_gender import (
    NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender,
)
from .types.nine_hundred_three_f2e0df1a8857bee538fc055417f0response import (
    NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
)
from .types.two_dd578ff7aba2721293dac66833b27d1response import TwoDd578Ff7Aba2721293Dac66833B27D1Response


OMIT = typing.cast(typing.Any, ...)


class UserClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUserClient
        """
        return self._raw_client

    def _0903f2e0df1a8857bee538fc055417f0(
        self,
        *,
        name: str,
        username: str,
        email: str,
        password: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response:
        """
        Parameters
        ----------
        name : str

        username : str

        email : str

        password : str

        lastname : typing.Optional[str]

        gender : typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response
            User registered and logged in successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user._0903f2e0df1a8857bee538fc055417f0(
            name="John",
            username="johndoe",
            email="johndoe@local-dev.com",
            password="12345678",
        )
        """
        _response = self._raw_client._0903f2e0df1a8857bee538fc055417f0(
            name=name,
            username=username,
            email=email,
            password=password,
            lastname=lastname,
            gender=gender,
            specialty_id=specialty_id,
            birthdate=birthdate,
            request_options=request_options,
        )
        return _response.data

    def _2dd578ff7aba2721293dac66833b27d1(
        self, *, login: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TwoDd578Ff7Aba2721293Dac66833B27D1Response:
        """
        Parameters
        ----------
        login : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TwoDd578Ff7Aba2721293Dac66833B27D1Response
            User logged in successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user._2dd578ff7aba2721293dac66833b27d1(
            login="johndoe@local-dev.com",
            password="12345678",
        )
        """
        _response = self._raw_client._2dd578ff7aba2721293dac66833b27d1(
            login=login, password=password, request_options=request_options
        )
        return _response.data

    def _99e9c2c91427f6bf63c2f0ef765a768f(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user._99e9c2c91427f6bf63c2f0ef765a768f()
        """
        _response = self._raw_client._99e9c2c91427f6bf63c2f0ef765a768f(request_options=request_options)
        return _response.data

    def a3d0997507d30b809dddae561603021c(
        self,
        *,
        name: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> A3D0997507D30B809Dddae561603021CResponse:
        """
        Parameters
        ----------
        name : str

        lastname : typing.Optional[str]

        gender : typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        A3D0997507D30B809Dddae561603021CResponse
            User updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.a3d0997507d30b809dddae561603021c(
            name="Pavel",
        )
        """
        _response = self._raw_client.a3d0997507d30b809dddae561603021c(
            name=name,
            lastname=lastname,
            gender=gender,
            specialty_id=specialty_id,
            birthdate=birthdate,
            request_options=request_options,
        )
        return _response.data

    def _51459f545f322a4e1699b12a9779d015(
        self, *, email: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user._51459f545f322a4e1699b12a9779d015()
        """
        _response = self._raw_client._51459f545f322a4e1699b12a9779d015(email=email, request_options=request_options)
        return _response.data

    def f00a621224a5ff49621a38e3eb5fa4af(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        salt: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        code : typing.Optional[str]

        salt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.f00a621224a5ff49621a38e3eb5fa4af()
        """
        _response = self._raw_client.f00a621224a5ff49621a38e3eb5fa4af(
            email=email, code=code, salt=salt, request_options=request_options
        )
        return _response.data

    def d8a40967986d4ecaaa24c601e38f6c16(
        self, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> D8A40967986D4Ecaaa24C601E38F6C16Response:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        D8A40967986D4Ecaaa24C601E38F6C16Response
            Username is available

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.d8a40967986d4ecaaa24c601e38f6c16(
            username="john_doe",
        )
        """
        _response = self._raw_client.d8a40967986d4ecaaa24c601e38f6c16(
            username=username, request_options=request_options
        )
        return _response.data

    def aa993c0c10bb692fa7fa6f326ce2cbb4(
        self, *, avatar: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response:
        """
        Parameters
        ----------
        avatar : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response
            Avatar uploaded successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user.aa993c0c10bb692fa7fa6f326ce2cbb4()
        """
        _response = self._raw_client.aa993c0c10bb692fa7fa6f326ce2cbb4(avatar=avatar, request_options=request_options)
        return _response.data

    def _1c53ec4a610b6f01266c0f838697fb42(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user._1c53ec4a610b6f01266c0f838697fb42()
        """
        _response = self._raw_client._1c53ec4a610b6f01266c0f838697fb42(request_options=request_options)
        return _response.data

    def _8fa33b3d9347ed8515b422c116fe5722(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Specialty]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Specialty]
            List of specialties

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.user._8fa33b3d9347ed8515b422c116fe5722()
        """
        _response = self._raw_client._8fa33b3d9347ed8515b422c116fe5722(request_options=request_options)
        return _response.data


class AsyncUserClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUserClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUserClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUserClient
        """
        return self._raw_client

    async def _0903f2e0df1a8857bee538fc055417f0(
        self,
        *,
        name: str,
        username: str,
        email: str,
        password: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response:
        """
        Parameters
        ----------
        name : str

        username : str

        email : str

        password : str

        lastname : typing.Optional[str]

        gender : typing.Optional[NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response
            User registered and logged in successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user._0903f2e0df1a8857bee538fc055417f0(
                name="John",
                username="johndoe",
                email="johndoe@local-dev.com",
                password="12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._0903f2e0df1a8857bee538fc055417f0(
            name=name,
            username=username,
            email=email,
            password=password,
            lastname=lastname,
            gender=gender,
            specialty_id=specialty_id,
            birthdate=birthdate,
            request_options=request_options,
        )
        return _response.data

    async def _2dd578ff7aba2721293dac66833b27d1(
        self, *, login: str, password: str, request_options: typing.Optional[RequestOptions] = None
    ) -> TwoDd578Ff7Aba2721293Dac66833B27D1Response:
        """
        Parameters
        ----------
        login : str

        password : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TwoDd578Ff7Aba2721293Dac66833B27D1Response
            User logged in successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user._2dd578ff7aba2721293dac66833b27d1(
                login="johndoe@local-dev.com",
                password="12345678",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client._2dd578ff7aba2721293dac66833b27d1(
            login=login, password=password, request_options=request_options
        )
        return _response.data

    async def _99e9c2c91427f6bf63c2f0ef765a768f(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user._99e9c2c91427f6bf63c2f0ef765a768f()


        asyncio.run(main())
        """
        _response = await self._raw_client._99e9c2c91427f6bf63c2f0ef765a768f(request_options=request_options)
        return _response.data

    async def a3d0997507d30b809dddae561603021c(
        self,
        *,
        name: str,
        lastname: typing.Optional[str] = OMIT,
        gender: typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender] = OMIT,
        specialty_id: typing.Optional[int] = OMIT,
        birthdate: typing.Optional[dt.date] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> A3D0997507D30B809Dddae561603021CResponse:
        """
        Parameters
        ----------
        name : str

        lastname : typing.Optional[str]

        gender : typing.Optional[A3D0997507D30B809Dddae561603021CRequestGender]

        specialty_id : typing.Optional[int]

        birthdate : typing.Optional[dt.date]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        A3D0997507D30B809Dddae561603021CResponse
            User updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.a3d0997507d30b809dddae561603021c(
                name="Pavel",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.a3d0997507d30b809dddae561603021c(
            name=name,
            lastname=lastname,
            gender=gender,
            specialty_id=specialty_id,
            birthdate=birthdate,
            request_options=request_options,
        )
        return _response.data

    async def _51459f545f322a4e1699b12a9779d015(
        self, *, email: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user._51459f545f322a4e1699b12a9779d015()


        asyncio.run(main())
        """
        _response = await self._raw_client._51459f545f322a4e1699b12a9779d015(
            email=email, request_options=request_options
        )
        return _response.data

    async def f00a621224a5ff49621a38e3eb5fa4af(
        self,
        *,
        email: typing.Optional[str] = OMIT,
        code: typing.Optional[str] = OMIT,
        salt: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        email : typing.Optional[str]

        code : typing.Optional[str]

        salt : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.f00a621224a5ff49621a38e3eb5fa4af()


        asyncio.run(main())
        """
        _response = await self._raw_client.f00a621224a5ff49621a38e3eb5fa4af(
            email=email, code=code, salt=salt, request_options=request_options
        )
        return _response.data

    async def d8a40967986d4ecaaa24c601e38f6c16(
        self, *, username: str, request_options: typing.Optional[RequestOptions] = None
    ) -> D8A40967986D4Ecaaa24C601E38F6C16Response:
        """
        Parameters
        ----------
        username : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        D8A40967986D4Ecaaa24C601E38F6C16Response
            Username is available

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.d8a40967986d4ecaaa24c601e38f6c16(
                username="john_doe",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.d8a40967986d4ecaaa24c601e38f6c16(
            username=username, request_options=request_options
        )
        return _response.data

    async def aa993c0c10bb692fa7fa6f326ce2cbb4(
        self, *, avatar: typing.Optional[core.File] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response:
        """
        Parameters
        ----------
        avatar : typing.Optional[core.File]
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response
            Avatar uploaded successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user.aa993c0c10bb692fa7fa6f326ce2cbb4()


        asyncio.run(main())
        """
        _response = await self._raw_client.aa993c0c10bb692fa7fa6f326ce2cbb4(
            avatar=avatar, request_options=request_options
        )
        return _response.data

    async def _1c53ec4a610b6f01266c0f838697fb42(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user._1c53ec4a610b6f01266c0f838697fb42()


        asyncio.run(main())
        """
        _response = await self._raw_client._1c53ec4a610b6f01266c0f838697fb42(request_options=request_options)
        return _response.data

    async def _8fa33b3d9347ed8515b422c116fe5722(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Specialty]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Specialty]
            List of specialties

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.user._8fa33b3d9347ed8515b422c116fe5722()


        asyncio.run(main())
        """
        _response = await self._raw_client._8fa33b3d9347ed8515b422c116fe5722(request_options=request_options)
        return _response.data
