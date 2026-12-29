# Reference
## Auth
<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L29-L68">register_user</a>(...) -> AuthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Crea una cuenta de estudiante en la plataforma.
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

client.auth.register_user(
    name="Ana Gómez",
    email="ana.gomez@example.com",
    password="SecurePass123!",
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

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` — Mínimo 8 caracteres, debe incluir letras y números.
    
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

<details><summary><code>client.auth.<a href="src/fern/auth/client.py#L70-L103">login_user</a>(...) -> AuthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Autentica al usuario y retorna un token JWT.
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

client.auth.login_user(
    email="ana.gomez@example.com",
    password="SecurePass123!",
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

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**password:** `str` 
    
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

## Labs
<details><summary><code>client.labs.<a href="src/fern/labs/client.py#L28-L77">get_labs</a>(...) -> LabListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna el catálogo completo de laboratorios. Permite filtrar por categoría
de vulnerabilidad OWASP y por nivel de dificultad.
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

client.labs.get_labs(
    category="injection",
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

**category:** `typing.Optional[str]` — Filtrar por categoría OWASP (e.g. injection, xss, broken-auth)
    
</dd>
</dl>

<dl>
<dd>

**difficulty:** `typing.Optional[GetLabsRequestDifficulty]` — Filtrar por nivel de dificultad
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` — Número de página para paginación
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Cantidad de resultados por página
    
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

<details><summary><code>client.labs.<a href="src/fern/labs/client.py#L79-L110">get_lab_by_id</a>(...) -> LabDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna el detalle completo de un laboratorio, incluyendo la descripción
de la vulnerabilidad, el fragmento de código vulnerable y las actividades
interactivas asociadas.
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

client.labs.get_lab_by_id(
    id="lab-001",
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

**id:** `str` — Identificador único del laboratorio
    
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

## Resolution
<details><summary><code>client.resolution.<a href="src/fern/resolution/client.py#L30-L83">submit_lab_answer</a>(...) -> SubmitResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Valiga la respuesta del estudiante para una actividad del laboratorio.
El sistema puede utilizar coincidencia exacta, lista de respuestas válidas
o validación por palabras clave. Retorna retroalimentación inmediata y
actualiza el puntaje del usuario.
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

client.resolution.submit_lab_answer(
    id="lab-001",
    activity_id_path_param="act-001",
    activity_id="act-001",
    answer="parameterized_query",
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

**id:** `str` — Identificador único del laboratorio
    
</dd>
</dl>

<dl>
<dd>

**activity_id_path_param:** `str` — Identificador único de la actividad
    
</dd>
</dl>

<dl>
<dd>

**activity_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**answer:** `SubmitRequestAnswer` — Respuesta del estudiante (string, índice de opción o lista de strings).
    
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

## Progress
<details><summary><code>client.progress.<a href="src/fern/progress/client.py#L28-L60">get_user_progress</a>(...) -> UserProgress</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna el progreso general del estudiante: puntaje acumulado, porcentaje
de avance, laboratorios completados y puntos de defensa obtenidos.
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

client.progress.get_user_progress(
    user_id="user-42",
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

**user_id:** `str` — Identificador único del usuario
    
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

<details><summary><code>client.progress.<a href="src/fern/progress/client.py#L62-L103">get_user_history</a>(...) -> HistoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna el historial completo de intentos realizados por el usuario,
incluyendo fecha, laboratorio, respuesta enviada y resultado obtenido.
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

client.progress.get_user_history(
    user_id="user-42",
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

**user_id:** `str` — Identificador único del usuario
    
</dd>
</dl>

<dl>
<dd>

**page:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` 
    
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

<details><summary><code>client.progress.<a href="src/fern/progress/client.py#L105-L137">get_user_badges</a>(...) -> BadgesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna las insignias (badges) que el usuario ha desbloqueado al completar
categorías específicas de vulnerabilidades.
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

client.progress.get_user_badges(
    user_id="user-42",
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

**user_id:** `str` — Identificador único del usuario
    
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

## Admin
<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L33-L129">create_lab</a>(...) -> LabDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Permite al administrador crear un nuevo laboratorio con su vulnerabilidad,
fragmento de código y actividades asociadas. Requiere rol `admin`.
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
from fern import FernApi, ActivityCreateRequest, ActivityCreateRequestType, ActivityCreateRequestValidationStrategy
from fern.environment import FernApiEnvironment
from fern.admin import LabCreateRequestDifficulty

client = FernApi(
    token="<token>",
    environment=FernApiEnvironment.DEFAULT,
)

client.admin.create_lab(
    title="XSS Reflejado en campo de búsqueda",
    description="Aprende a identificar y prevenir Cross-Site Scripting en parámetros de URL.",
    category="xss",
    owasp_ref="A03:2021",
    difficulty=LabCreateRequestDifficulty.BEGINNER,
    points=150,
    theory="XSS ocurre cuando scripts maliciosos son inyectados en páginas web vistas por otros usuarios...",
    vulnerable_code="document.getElementById(\'result\').innerHTML = userInput;",
    vulnerability_id="vuln-xss",
    activities=[
        ActivityCreateRequest(
            type=ActivityCreateRequestType.MULTIPLE_CHOICE,
            question="¿Qué función usarías para sanitizar la salida en el navegador?",
            correct_answer="textContent",
            validation_strategy=ActivityCreateRequestValidationStrategy.EXACT_MATCH,
        )
    ],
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

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**category:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**owasp_ref:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**difficulty:** `LabCreateRequestDifficulty` 
    
</dd>
</dl>

<dl>
<dd>

**points:** `int` 
    
</dd>
</dl>

<dl>
<dd>

**theory:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**vulnerable_code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**vulnerability_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**activities:** `typing.List[ActivityCreateRequest]` 
    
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L131-L160">get_lab_by_id_for_admin</a>(...) -> LabDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna el detalle completo de un laboratorio, incluyendo las respuestas correctas de sus actividades. Requiere rol `admin`.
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

client.admin.get_lab_by_id_for_admin(
    id="lab-001",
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

**id:** `str` — Identificador único del laboratorio
    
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L162-L235">update_lab</a>(...) -> LabDetail</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Actualiza los datos de un laboratorio existente. Requiere rol `admin`.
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

client.admin.update_lab(
    id="lab-001",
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

**id:** `str` — Identificador único del laboratorio
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**category:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**owasp_ref:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**difficulty:** `typing.Optional[LabUpdateRequestDifficulty]` 
    
</dd>
</dl>

<dl>
<dd>

**points:** `typing.Optional[int]` 
    
</dd>
</dl>

<dl>
<dd>

**theory:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**vulnerable_code:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**activities:** `typing.Optional[typing.List[ActivityCreateRequest]]` 
    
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L237-L265">delete_lab</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Elimina un laboratorio del catálogo. Requiere rol `admin`.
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

client.admin.delete_lab(
    id="lab-001",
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

**id:** `str` — Identificador único del laboratorio
    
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

<details><summary><code>client.admin.<a href="src/fern/admin/client.py#L267-L293">get_metrics</a>() -> MetricsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Retorna métricas generales de la plataforma: total de usuarios registrados,
laboratorios completados, intentos realizados y laboratorios más populares.
Requiere rol `admin`.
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

client.admin.get_metrics()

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

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

