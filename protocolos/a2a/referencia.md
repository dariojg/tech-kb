# Referencia de A2A

## SDK de Python
```bash
uv pip install "a2a-sdk[http-server]" httpx
```
Paquete PyPI `a2a-sdk` (1.4.1 en las pruebas). El extra `http-server` trae Starlette y SSE.

## Piezas del servidor
| Pieza | Módulo |
|---|---|
| `AgentExecutor`, `RequestContext` | `a2a.server.agent_execution` |
| `EventQueue` | `a2a.server.events` |
| `DefaultRequestHandler` | `a2a.server.request_handlers` |
| `create_agent_card_routes`, `create_jsonrpc_routes` | `a2a.server.routes` |
| `InMemoryTaskStore` (también hay uno con base de datos) | `a2a.server.tasks` |
| `AgentCard`, `AgentSkill`, `AgentInterface`, `AgentCapabilities`, `TaskState` | `a2a.types` |
| `new_task_from_user_message`, `new_text_status_update_event`, `new_text_artifact_update_event` | `a2a.helpers` |

## Piezas del cliente
`A2ACardResolver(httpx_client, base_url).get_agent_card()`, `create_client(agent=..., client_config=ClientConfig(streaming=False))`, `client.send_message(SendMessageRequest(...))`.

## Estados
`TASK_STATE_SUBMITTED`, `WORKING`, `INPUT_REQUIRED`, `AUTH_REQUIRED`, `COMPLETED`, `FAILED`, `CANCELED`, `REJECTED`.

## Errores JSON-RPC
`-32601` método inexistente. Específicos de A2A: `TaskNotFoundError` (-32001), `TaskNotCancelableError` (-32002), `VersionNotSupportedError` (-32009).

## Cabecera de versión
`A2A-Version: 1.0`.
