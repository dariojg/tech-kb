import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import * as z from 'zod/v4';

const STOCK: Record<string, number> = { SILLA: 12, MESA: 3, LAMPARA: 0 };

function crearServidor(): McpServer {
    const server = new McpServer({ name: 'inventario-ts', version: '1.0.0' });

    server.registerTool(
        'stock',
        {
            description: 'Devuelve las unidades disponibles de un producto (0 si no existe).',
            inputSchema: z.object({ sku: z.string().describe('Codigo del producto, ej. SILLA') })
        },
        async ({ sku }) => ({
            content: [{ type: 'text', text: String(STOCK[sku.toUpperCase()] ?? 0) }]
        })
    );

    server.registerTool(
        'reponer',
        {
            description: 'Suma unidades al stock de un producto y devuelve el nuevo total.',
            inputSchema: z.object({
                sku: z.string().describe('Codigo del producto'),
                cantidad: z.number().int().min(1).max(1000).describe('Unidades a sumar')
            })
        },
        async ({ sku, cantidad }) => {
            const clave = sku.toUpperCase();
            STOCK[clave] = (STOCK[clave] ?? 0) + cantidad;
            return { content: [{ type: 'text', text: `${clave}: ${STOCK[clave]}` }] };
        }
    );

    return server;
}

void serveStdio(crearServidor);
// stdout lleva el protocolo: los mensajes de log van a stderr
console.error('inventario-ts escuchando por stdio');
