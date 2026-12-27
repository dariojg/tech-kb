"""Agente A2A minimo: recibe un texto y devuelve su cantidad de palabras y la primera oracion."""
import uvicorn
from starlette.applications import Starlette

from a2a.helpers import (
    get_message_text,
    new_task_from_user_message,
    new_text_artifact_update_event,
    new_text_status_update_event,
)
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentInterface,
    AgentSkill,
    TaskState,
)

URL = "http://127.0.0.1:9999"


class ResumenExecutor(AgentExecutor):
    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        # 1. registrar la tarea  2. avisar que esta trabajando  3. entregar resultado  4. cerrar
        tarea = context.current_task or new_task_from_user_message(context.message)
        await event_queue.enqueue_event(tarea)

        texto = get_message_text(context.message)
        await event_queue.enqueue_event(
            new_text_status_update_event(
                tarea.id, tarea.context_id, TaskState.TASK_STATE_WORKING, "Leyendo el texto"
            )
        )

        palabras = len(texto.split())
        primera = texto.split(".")[0].strip()
        await event_queue.enqueue_event(
            new_text_artifact_update_event(
                tarea.id, tarea.context_id, "resumen",
                f"{palabras} palabras. Primera oracion: {primera}",
                last_chunk=True,
            )
        )
        await event_queue.enqueue_event(
            new_text_status_update_event(
                tarea.id, tarea.context_id, TaskState.TASK_STATE_COMPLETED, "Listo"
            )
        )

    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        raise NotImplementedError("este agente no se puede cancelar")


tarjeta = AgentCard(
    name="Agente de resumen",
    description="Cuenta las palabras de un texto y devuelve su primera oracion.",
    version="1.0.0",
    supported_interfaces=[
        AgentInterface(protocol_binding="JSONRPC", url=URL, protocol_version="1.0")
    ],
    capabilities=AgentCapabilities(streaming=False),
    default_input_modes=["text/plain"],
    default_output_modes=["text/plain"],
    skills=[
        AgentSkill(
            id="resumen",
            name="Resumen basico",
            description="Cuenta palabras y extrae la primera oracion.",
            tags=["texto"],
            examples=["Hola mundo. Esto es una prueba."],
        )
    ],
)

handler = DefaultRequestHandler(
    agent_executor=ResumenExecutor(),
    task_store=InMemoryTaskStore(),
    agent_card=tarjeta,
)

app = Starlette(routes=[*create_agent_card_routes(tarjeta), *create_jsonrpc_routes(handler, "/")])

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=9999, log_level="warning")
