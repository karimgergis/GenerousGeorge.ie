/**
 * AGENT ARCHITECTURE TYPES
 * Based on schemas/agent-contract.json
 */

// 1. Core Agent Configuration
export type AgentRole = 'ROUTER' | 'MANAGER' | 'SPECIALIST';

export interface AgentConfig {
  id: string;
  role: AgentRole;
  systemPrompt: string;
  guardrails: {
    inputValidation: boolean;
    piiRedaction: boolean;
    maxSteps: number;
  };
  capabilities: {
    tools: string[]; // IDs of allowed tools
  };
}

// 2. The Router Agent (Latency Sensitive)
// Classifies user input to direct traffic
export type UserIntent = 'BUY_INTENT' | 'SUPPORT_QUERY' | 'ACTIVITY_REQUEST' | 'UNKNOWN';

export interface RouterOutput {
  intent: UserIntent;
  confidence: number;
  routingAction: 'REDIRECT_STRIPE' | 'INVOKE_MANAGER' | 'SERVE_STATIC_ASSET';
  targetUrl?: string; // For redirects
}

// 3. Poka-yoke Tool Registry (Strongly Typed)
// These define the inputs the LLM is allowed to generate

export interface InventoryToolInput {
  topic?: string;
  ageRange?: '3-5' | '6-9' | '9-12';
  maxPrice?: number;
}

export interface ActivityToolInput {
  type: 'coloring' | 'maze' | 'wordsearch';
  theme: 'space' | 'nature' | 'animals';
}

/**
 * MOCK IMPLEMENTATION OF REGISTRY
 * In production, this would use Zod for runtime validation.
 */
export const ToolRegistry = {
  'tool.inventory.search': {
    id: 'tool.inventory.search',
    description: 'Search the book catalog by topic, age, or price.',
    parameters: {
      type: 'object',
      properties: {
        topic: { type: 'string', description: 'Keywords like space, animals, ireland' },
        ageRange: { type: 'string', enum: ['3-5', '6-9', '9-12'] },
        maxPrice: { type: 'number' }
      }
    }
  },
  'tool.activities.get': {
    id: 'tool.activities.get',
    description: 'Retrieve a link to a printable activity sheet.',
    parameters: {
      type: 'object',
      properties: {
        type: { type: 'string', enum: ['coloring', 'maze'] },
        theme: { type: 'string' }
      },
      required: ['type']
    }
  }
};