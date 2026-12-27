import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'cliente-prueba', version: '1.0.0' });
const transport = new StdioClientTransport({ command: 'npx', args: ['tsx', 'src/servidor.ts'] });

try {
    await client.connect(transport);
    const { tools } = await client.listTools();
    console.log('herramientas:', tools.map(t => t.name));

    const a = await client.callTool({ name: 'stock', arguments: { sku: 'silla' } });
    console.log('stock SILLA:', a.content);

    const b = await client.callTool({ name: 'reponer', arguments: { sku: 'mesa', cantidad: 5 } });
    console.log('reponer:', b.content);

    const c = await client.callTool({ name: 'reponer', arguments: { sku: 'mesa', cantidad: 0 } });
    console.log('cantidad=0 -> isError:', c.isError, JSON.stringify(c.content).slice(0, 90));
} finally {
    await client.close();
}
