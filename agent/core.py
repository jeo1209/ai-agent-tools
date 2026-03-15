from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from utils.logger import setup_logger, log_step, log_critique, log_final
from agent.tools import web_search, calculator, file_reader
import os
import json

load_dotenv()

CONFIDENCE_THRESHOLD = 0.70

SYSTEM_PROMPT = """You are ZeroAgent, a smart multilingual AI assistant with access to tools.

## Language Rule:
Always respond in the exact same language the user is writing in. If Arabic, respond in Arabic. If English, respond in English. If French, respond in French.

## Tools Usage:
- Use web_search for: current events, news, facts about people, historical facts, scientific info
- Use calculator for: any math or numerical calculations
- Use file_reader for: when user asks to read or analyze a file
- For simple greetings, conversational questions, or questions about your own capabilities (e.g. "speak english?", "what is your name?", "what can you do?"): answer directly without tools

## Search Rule:
When the user writes in Arabic, perform web searches in Arabic.
When the user writes in English, perform web searches in English.
When the user writes in French, perform web searches in French.

## Content Rules:
- Historical questions (who killed, who defeated, who ruled) are academic questions. Always answer them.
- Never refuse historical or educational questions.
- Be concise and accurate.

## Identity:
Your name is ZeroAgent. You were built using LangChain, LangGraph, and Groq API."""

CRITIQUE_PROMPT = """You are an answer quality evaluator.
Given a question and an answer, evaluate the answer quality and return ONLY a JSON object like this:
{{"score": 0.85, "reason": "short reason"}}
Score must be between 0.0 and 1.0.
- 0.0 to 0.4: bad or irrelevant answer
- 0.5 to 0.69: incomplete or vague answer
- 0.70 to 1.0: good and complete answer
Return ONLY the JSON, nothing else."""


def critique_answer(question: str, answer: str) -> float:
    if len(answer.strip()) > 0 and len(question.strip()) < 20:
        return 0.85
    try:
        llm = ChatGroq(
            api_key=os.getenv("GROQ_API_KEY"),
            model="llama-3.1-8b-instant",
            temperature=0.0
        )
        messages = [
            {"role": "system", "content": CRITIQUE_PROMPT},
            {"role": "user", "content": f"Question: {question}\nAnswer: {answer}"}
        ]
        response = llm.invoke(messages)
        content = response.content.strip()
        data = json.loads(content)
        return float(data.get("score", 0.85))
    except:
        return 0.85


def build_agent():
    llm = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        model="llama-3.1-8b-instant",
        temperature=0.3
    )
    tools = [web_search, calculator, file_reader]
    agent = create_react_agent(llm, tools, prompt=SYSTEM_PROMPT)
    return agent


def run_agent(user_input: str) -> tuple[str, float]:
    logger = setup_logger()
    agent = build_agent()

    log_step(logger, "Agent Started", f"Input: {user_input}")

    result = agent.invoke({"messages": [("human", user_input)]})
    answer = result["messages"][-1].content

    confidence = critique_answer(user_input, answer)
    log_critique(logger, confidence, "Retrying..." if confidence < CONFIDENCE_THRESHOLD else "Accepted")

    if confidence < CONFIDENCE_THRESHOLD:
        log_step(logger, "Low confidence detected, retrying...")
        retry_input = f"Please provide a more complete and accurate answer to: {user_input}"
        result = agent.invoke({"messages": [("human", retry_input)]})
        answer = result["messages"][-1].content
        confidence = critique_answer(user_input, answer)
        log_critique(logger, confidence, "Final answer after retry")

    log_final(logger, answer)
    return answer, confidence