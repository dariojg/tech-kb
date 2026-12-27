import { readFile } from 'node:fs/promises';
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import { registerAppResource, registerAppTool, RESOURCE_MIME_TYPE } from '@modelcontextprotocol/ext-apps/server';

const resourceUri = 'ui://reloj/interfaz.html';

function crearServidor(): McpServer {
    const server = new McpServer({ name: 'reloj-app', version: '1.0.0' });

    // La herramienta apunta a su interfaz con _meta.ui.resourceUri
    registerAppTool(
        server,
        'hora',
        {
            title: 'Hora',
            description: 'Devuelve la hora actual del servidor y muestra un reloj.',
            _meta: { ui: { resourceUri } }
        },
        async () => ({ content: [{ type: 'text', text: new Date().toLocaleTimeString('es-AR') }] })
    );

    // La interfaz es un recurso ui:// con un MIME especial
    registerAppResource(server, resourceUri, resourceUri, { mimeType: RESOURCE_MIME_TYPE }, async () => ({
        contents: [
            {
                uri: resourceUri,
                mimeType: RESOURCE_MIME_TYPE,
                text: await readFile(new URL('./interfaz.html', import.meta.url), 'utf-8')
            }
        ]
    }));

    return server;
}

void serveStdio(crearServidor);
console.error('reloj-app escuchando por stdio');
