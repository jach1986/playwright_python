# playwright_python

Pruebas end-to-end con Playwright y pytest.

## Instalación

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

## Configuración de ambientes

Cada ambiente lee su propio archivo en la raíz del proyecto: `.env.dev`,
`.env.staging` o `.env.prod`. Estos archivos no se suben al repositorio, así que
debes crearlos a partir de `.env.example`:

```powershell
Copy-Item .env.example .env.prod
```

Para otro ambiente, copia el ejemplo con su nombre y ajusta los valores.

| Variable              | Descripción                                        |
| --------------------- | -------------------------------------------------- |
| `BASE_URL`            | URL de la aplicación bajo prueba                   |
| `IGNORE_HTTPS_ERRORS` | `true` para ignorar errores de certificados HTTPS  |
| `STANDARD_USERNAME`   | Usuario con el que inician sesión las pruebas      |
| `STANDARD_PASSWORD`   | Contraseña de ese usuario                          |

## Ejecución

```powershell
pytest                                   # usa prod por defecto
$env:TEST_ENV="staging"; pytest          # usa .env.staging
```

`TEST_ENV` queda definida en la terminal hasta que la cierres o ejecutes
`Remove-Item Env:TEST_ENV`.
