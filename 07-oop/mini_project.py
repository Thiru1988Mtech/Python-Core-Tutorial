"""
Mini Project — Agent / LLM / Tools / Memory / Retriever skeleton

    Agent
     |- LLM
     |- Tools
     |- Memory
     |- Retriever

A minimal, runnable preview of an Agentic AI architecture built with
composition. Nothing here calls a real API -- it's the class shape,
not the model -- so it stays a self-contained OOP exercise.
"""
from abc import ABC, abstractmethod


class LLM:
    """Stand-in for a language model call."""
    def __init__(self, model_name: str = "demo-llm"):
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        return f"[{self.model_name}] response to: {prompt[:60]}..."


class Tool(ABC):
    name: str = "base_tool"

    @abstractmethod
    def run(self, **kwargs) -> str:
        ...


class CalculatorTool(Tool):
    name = "calculator"

    def run(self, expression: str = "") -> str:
        try:
            return str(eval(expression, {"__builtins__": {}}))
        except Exception as e:
            return f"error: {e}"


class SearchTool(Tool):
    name = "search"

    def run(self, query: str = "") -> str:
        return f"top result for '{query}': (stub result)"


class Memory:
    """Simple conversational memory -- a list under the hood."""
    def __init__(self):
        self._history: list[dict] = []

    def remember(self, role: str, content: str) -> None:
        self._history.append({"role": role, "content": content})

    def recall(self, last_n: int = 5) -> list[dict]:
        return self._history[-last_n:]


class Retriever:
    """Stand-in for a document retriever over some knowledge base."""
    def __init__(self, documents: list[str]):
        self.documents = documents

    def retrieve(self, query: str, top_k: int = 2) -> list[str]:
        # naive keyword match -- a real retriever would use embeddings
        scored = [(doc, sum(word in doc.lower() for word in query.lower().split()))
                  for doc in self.documents]
        scored.sort(key=lambda pair: pair[1], reverse=True)
        return [doc for doc, score in scored[:top_k] if score > 0]


class Agent:
    """Composes an LLM, a set of Tools, Memory, and a Retriever."""
    def __init__(self, llm: LLM, tools: list[Tool], memory: Memory, retriever: Retriever):
        self.llm = llm
        self.tools = {tool.name: tool for tool in tools}
        self.memory = memory
        self.retriever = retriever

    def ask(self, user_input: str) -> str:
        self.memory.remember("user", user_input)
        context_docs = self.retriever.retrieve(user_input)
        context = " | ".join(context_docs) if context_docs else "no context found"
        response = self.llm.generate(f"{user_input}\n\nContext: {context}")
        self.memory.remember("assistant", response)
        return response

    def use_tool(self, tool_name: str, **kwargs) -> str:
        if tool_name not in self.tools:
            raise KeyError(f"Unknown tool: {tool_name}")
        return self.tools[tool_name].run(**kwargs)


if __name__ == "__main__":
    kb = [
        "Python is a general-purpose programming language.",
        "Pandas is used for data analysis in Python.",
        "RAG combines retrieval with generation for better answers.",
    ]
    agent = Agent(
        llm=LLM("demo-llm"),
        tools=[CalculatorTool(), SearchTool()],
        memory=Memory(),
        retriever=Retriever(kb),
    )

    print(agent.ask("Tell me about Python and pandas"))
    print(agent.use_tool("calculator", expression="12 * (3 + 4)"))
    print(agent.use_tool("search", query="RAG architecture"))
    print("Memory so far:", agent.memory.recall())
