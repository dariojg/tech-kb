import { createMcpExpressApp } from '@modelcontextprotocol/express';
import { toNodeHandler } from '@modelcontextprotocol/node';
import { createMcpHandler, McpServer } from '@modelcontextprotocol/server';
import * as z from 'zod/v4';

const STOCK: Record<string, number> = { SILLA: 12, MESA: 3, LAMPARA: 0 };

// La fabrica corre una vez por pedido y devuelve un servidor nuevo
const handler = createMcpHandler(() => {
    const server = new McpServer({ name: 'inventario-ts-http', version: '1.0.0' });
    server.registerTool(
        'stock',
        {
            description: 'Devuelve las unidades disponibles de un producto (0 si no existe).',
            inputSchema: z.object({ sku: z.string() })
        },
        async ({ sku }) => ({ content: [{ type: 'text', text: String(STOCK[sku.toUpperCase()] ?? 0) }] })
    );
    return server;
});

const app = createMcpExpressApp();
const node = toNodeHandler(handler);
app.all('/mcp', (req, res) => void node(req, res, req.body));
app.listen(3000, '127.0.0.1', () => console.error('MCP por HTTP en http://127.0.0.1:3000/mcp'));
