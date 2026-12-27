import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'prueba', version: '1.0.0' });
try {
    await client.connect(new StdioClientTransport({ command: 'npx', args: ['tsx', 'src/servidor.ts'] }));

    const { tools } = await client.listTools();
    const hora = tools.find(t => t.name === 'hora')!;
    console.log('_meta de la herramienta:', JSON.stringify(hora._meta));

    const { resources } = await client.listResources();
    console.log('recursos:', resources.map(r => `${r.uri} (${r.mimeType})`));

    const r = await client.readResource({ uri: 'ui://reloj/interfaz.html' });
    const c = r.contents[0] as { mimeType?: string; text?: string };
    console.log('mime:', c.mimeType, '| html de', c.text?.length, 'caracteres | empieza con', JSON.stringify(c.text?.slice(0, 15)));

    const out = await client.callTool({ name: 'hora', arguments: {} });
    console.log('callTool:', JSON.stringify(out.content));
} finally {
    await client.close();
}
