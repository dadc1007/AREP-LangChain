import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq


def build_chain():
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a concise academic assistant. Respond clearly.",
            ),
            ("human", "Question: {question}"),
        ]
    )

    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    llm = ChatGroq(model=model_name, temperature=0)
    parser = StrOutputParser()
    return prompt | llm | parser


def main():
    load_dotenv()

    chain = build_chain()

    sample_questions = [
        "What is LangChain in the context of LLM applications and when should I use it?",
        "Explain in simple terms what prompt templates do.",
    ]

    print("=== LangChain LLM Chain Demo ===")
    print(f"Using Groq model: {os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')}")
    for question in sample_questions:
        try:
            response = chain.invoke({"question": question})
            print(f"\nQ: {question}\nA: {response}")
        except Exception as exc:
            print("\n[Groq Error] Could not generate a response with Groq model.")
            print("Make sure GROQ_API_KEY is set and the model name is valid.")
            print("Set .env with GROQ_API_KEY=your_key and optionally GROQ_MODEL=llama-3.3-70b-versatile")
            print(f"Details: {exc}")
            break


if __name__ == "__main__":
    main()
