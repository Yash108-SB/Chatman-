import json
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import SystemMessage, HumanMessage
from retrieval_graph.state import AgentState
from retrieval_graph.prompts import ROUTER_SYSTEM_PROMPT, RESPONSE_SYSTEM_PROMPT
from retrieval_graph.utils import format_docs
from retrieval_graph.configuration import AgentConfiguration
from shared.utils import load_chat_model
from shared.retrieval import make_retriever

config = AgentConfiguration()

async def check_query_type(state: AgentState):
    """Use a small model to decide: retrieve docs or answer directly"""
    model=load_chat_model(config.router_model)
    response= await model.ainvoke([
        SystemMessage(content=ROUTER_SYSTEM_PROMPT),
        HumanMessage(content=state["query"]),
    ])

    try:
        result = json.loads(response.content)
        route = result.get("route", "retrieve")
    except json.JSONDecodeError:
        route = "retrieve"
    return {"route" : route}
def route_query(state: AgentState):
    """Conditional edge: route to retrieval or direct answer."""
    if state["route"] == "retrieve":
        return "retrieve_documents"
    return "direct_answer"

async def retrieve_documents(state: AgentState):
    """Fetch relevant document chunks from Qdrant."""
    retriever = make_retriever(config)
    docs = await retriever.ainvoke(state["query"])
    return {"documents" : docs}


async def generate_response(state: AgentState):
    """Generate answer using retrieved documents as context."""
    context = format_docs(state.get("documents", []))
    model = load_chat_model(config.query_model)
    prompt = RESPONSE_SYSTEM_PROMPT.format(context=context)
    response = await model.ainvoke([
        SystemMessage(content=prompt),
        *state.get("messages", []),
        HumanMessage(content=state["query"]),
    ])
    return {"messages": [response]}


async def direct_answer(state: AgentState):
    """Answer general questions without document retrieval."""
    model = load_chat_model(config.query_model)
    response = await model.ainvoke([
        SystemMessage(content="You are a helpful assistant. Answer the question directly."),
        *state.get("messages", []),
        HumanMessage(content=state["query"]),
    ])
    return {"messages": [response]}

builder = StateGraph(AgentState)
builder.add_node("check_query_type", check_query_type)
builder.add_node("retrieve_documents", retrieve_documents)
builder.add_node("generate_response", generate_response)
builder.add_node("direct_answer", direct_answer)

builder.add_edge(START, "check_query_type")
builder.add_conditional_edges("check_query_type", route_query)
builder.add_edge("retrieve_documents", "generate_response")
builder.add_edge("generate_response", END)
builder.add_edge("direct_answer", END)

graph = builder.compile()
