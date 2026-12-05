# Reference
## Financings
<details><summary><code>client.financings.<a href="src/fern/financings/client.py#L30-L70">get_contracts</a>(...) -> ResponseFinancingsContractList</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Método para obter a lista de contratos de empréstimo mantidos pelo cliente na instituição transmissora e para os quais ele tenha fornecido consentimento
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.financings.get_contracts()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**page:** `typing.Optional[int]` — Número da página que está sendo requisitada (o valor da primeira página é 1).
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Quantidade total de registros por páginas.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.financings.<a href="src/fern/financings/client.py#L72-L107">get_contracts_contract_id</a>(...) -> ResponseFinancingsContract</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Método para obter os dados do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.financings.get_contracts_contract_id(
    contract_id="contractId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — Identificador do contrato para todos os tipos de operação de crédito.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.financings.<a href="src/fern/financings/client.py#L109-L157">get_contracts_contract_id_warranties</a>(...) -> ResponseFinancingsWarranties</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Método para obter a lista de garantias vinculadas ao contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.financings.get_contracts_contract_id_warranties(
    contract_id="contractId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — Identificador do contrato para todos os tipos de operação de crédito.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Número da página que está sendo requisitada (o valor da primeira página é 1).
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Quantidade total de registros por páginas.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.financings.<a href="src/fern/financings/client.py#L159-L207">get_contracts_contract_id_scheduled_instalments</a>(...) -> ResponseFinancingsInstalments</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Método para obter os dados do cronograma de parcelas do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.financings.get_contracts_contract_id_scheduled_instalments(
    contract_id="contractId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — Identificador do contrato para todos os tipos de operação de crédito.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Número da página que está sendo requisitada (o valor da primeira página é 1).
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Quantidade total de registros por páginas.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.financings.<a href="src/fern/financings/client.py#L209-L257">get_contracts_contract_id_payments</a>(...) -> ResponseFinancingsPayments</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Método para obter os dados de pagamentos do contrato de financiamento identificado por contractId mantido pelo cliente na instituição transmissora
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from fern import FernApi
from fern.environment import FernApiEnvironment

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.financings.get_contracts_contract_id_payments(
    contract_id="contractId",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**contract_id:** `str` — Identificador do contrato para todos os tipos de operação de crédito.
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Número da página que está sendo requisitada (o valor da primeira página é 1).
    
</dd>
</dl>

<dl>
<dd>

**page_size:** `typing.Optional[int]` — Quantidade total de registros por páginas.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

