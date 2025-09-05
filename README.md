# OpenAI Agent SDK – Custom Runner

## 🔹 What is a Custom Runner?

In the OpenAI Agent SDK, the **AgentRunner** is responsible for running an agent and managing its lifecycle, including sending inputs to the model and returning outputs.  

A **Custom Runner** is when we **subclass `AgentRunner`** to modify or extend this behavior.  

---

## 🔹 Why Use a Custom Runner?

We use a Custom Runner to gain **full control over agent execution**. Common reasons include:

1. **Logging and Debugging**  
   Track exactly when an agent starts, finishes, and what outputs it produces.

2. **Pre- or Post-Processing**  
   Modify or analyze inputs before sending them to the agent, or transform outputs before returning them.

3. **Integration with External Tools**  
   Connect agent execution to dashboards, databases, or monitoring systems.

4. **Custom Workflows**  
   Add retries, validation, or special handling for complex tasks without modifying the agent itself.

---

## 🔹 Implementation Example

```python
from agents import Agent, Runner
from agents.run import AgentRunner, set_default_agent_runner

# ------------------ Custom Runner ------------------
class CustomAgentRunner(AgentRunner):
    async def run(self, starting_agent, input, **kwargs):
        print("--------------------- CustomAgentRunner.run() --------------------------")
        
        # Call the original run method
        result = await super().run(starting_agent, input, **kwargs)
        
        # Optional: custom post-processing
        # result.final_output = f"[Custom] {result.final_output}"
        
        return result

# Set as the default runner
set_default_agent_runner(CustomAgentRunner())

# ------------------ Create Agent ------------------
agent = Agent(name="Assistant", instructions="You are a helpful assistant", model=model)

# ------------------ Run Agent ------------------
async def main():
    result = await Runner.run(agent, "Hi! How are you?")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

```
---

## 🔹 Key Concepts

| Component | Purpose | Why We Use It |
|-----------|---------|---------------|
| `AgentRunner` | Runs an agent and manages execution | Provides default execution flow |
| `CustomAgentRunner` | Subclass of `AgentRunner` | Allows custom logging, preprocessing, postprocessing, or monitoring |
| `set_default_agent_runner()` | Registers your custom runner globally | Ensures all `Runner.run()` calls use your custom logic |
| `Runner.run()` | Executes the agent asynchronously | Simplifies obtaining the agent's final output |

---

## 🔹 Use Cases

- Track inputs and outputs for debugging or auditing.

- Automatically format or filter agent responses.

- Add retry or fallback logic for failed runs.

- Integrate with monitoring dashboards like Sentry, Prometheus, or custom tools.

- Experiment with advanced workflows across multiple agents.

---

## 🔹 Summary

A Custom Runner enhances the default agent execution without replacing the agent itself. It allows you to:

- Monitor agent execution

- Modify outputs dynamically

- Add advanced logic

- Integrate with external systems

This makes your AI workflows more robust, transparent, and customizable.