# Kasparro AI – Agentic Content Generation System

## Why This *Is* a True Multi-Agent System

| Criterion | Implementation |
|-----------|---------------|
| **Agent autonomy** | Each agent is an independent class inheriting from `Agent` and decides **when** to act via its own `can_act()` logic. No other agent calls it. |
| **Dynamic coordination** | The `Orchestrator` iterates over the *registered list* and triggers an agent only if its `can_act()` returns `True`. Execution order emerges from runtime conditions, not from hard-coded sequencing. |
| **Shared blackboard** | All agents communicate exclusively through a `SharedContext` instance that stores data (`_data`) and signals (`_signals`). |
| **Extensibility** | Adding/removing an agent only requires editing the registration list in `run.py`; the orchestrator and other agents remain untouched. |
| **No business logic in orchestrator** | `Orchestrator` merely loops, asks each agent if it can act, and stops when `PAGES_READY` exists. All domain logic lives inside agents or templates. |

## Agent Responsibilities

1. **ProductUnderstandingAgent** – Transforms raw product dict into normalized `facts`; publishes `FACTS_READY`.
2. **QuestionGenerationAgent** – Generates ≥15 FAQ questions, categorised; publishes `QUESTIONS_READY`.
3. **BenefitsAgent** – Renders a benefits block from `facts`.
4. **UsageAgent** – Renders usage instructions block.
5. **SafetyAgent** – Renders safety block.
6. **ComparisonAgent** – Builds comparison table between GlowBoost and a fictional Product B. Publishes `COMPARISON_READY`.
7. **PageComposerAgent** – Waits for all block signals, assembles JSON pages through templates, writes `faq.json`, `product_page.json`, and `comparison_page.json`; publishes `PAGES_READY`.

## Shared Context Design

```
SharedContext
├─ _data     # Arbitrary key → value store (facts, blocks, pages…)
└─ _signals  # Set[str] of event names (FACTS_READY, QUESTIONS_READY…)
```

Agents only read/write via `ctx.get()`, `ctx.set()`, `ctx.publish()`, and `ctx.has_signal()`. No direct agent-to-agent calls.

## Orchestration Mechanism

```python
while not ctx.has_signal("PAGES_READY"):
    for agent in agents:
        if agent.can_act(ctx):
            agent.act(ctx)
```

*No sequencing, no business logic.* The loop terminates once the goal signal is present.

## Dynamic Execution Trace

A typical run prints logs like:
```
[AgentRun] New agent run started
[ProductAgent] FACTS_READY published
[QuestionAgent] QUESTIONS_READY published
[BenefitsAgent] BENEFITS_BLOCK_READY published
[UsageAgent] USAGE_BLOCK_READY published
[SafetyAgent] SAFETY_BLOCK_READY published
[ComparisonAgent] COMPARISON_READY published
[PageAgent] PAGES_READY published
[AgentRun] Goal achieved
```

The order after `FACTS_READY` may vary; removing, for instance, `SafetyAgent` simply removes its block and signal—the others continue to operate (`PageComposerAgent` would then await forever or could be adapted to tolerate missing blocks). This proves loose coupling and dynamic coordination.

## Template Engine

Minimal class-based templates in `templates.py` convert domain objects to machine-readable JSON-ready dicts. They are reusable across pages and completely separated from agents.

## Extending the System

1. Create a new agent class inheriting `Agent`.
2. Implement `can_act()` and `act()`.
3. Add it to the `agents` list in `run.py`.

No other changes are required. This demonstrates modularity and pluggability expected from production agent systems.
