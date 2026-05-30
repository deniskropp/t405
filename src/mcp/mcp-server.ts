import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { CallToolRequestSchema, ListToolsRequestSchema } from "@modelcontextprotocol/sdk/types.js";

const server = new Server({ name: "rites-v1.5", version: "1.5.0" }, { capabilities: { tools: {} } });

const TOOLS = [
  { name: "ascension_execute", description: "Execute Rite of Ascension v1.5" },
  { name: "initiation_execute", description: "Execute Rite of Initiation v1.5" }
];

server.setRequestHandler(ListToolsRequestSchema, async () => ({ tools: TOOLS }));

server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { name } = request.params;
  return {
    content: [{ type: "text", text: `Executed tool: ${name} (stub)` }]
  };
});

const transport = new StdioServerTransport();
server.connect(transport);
console.error("MCP Server for Rites v1.5 started");