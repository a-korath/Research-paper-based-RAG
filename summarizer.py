# pdf parser and emmbeder
from dotenv import load_dotenv
from pathlib import Path
from PIL import Image
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
import base64
import os
import io
import csv
import torch
import time
import asyncio
from pdf_parser import pdf_parser
load_dotenv()

texts, tables, images = pdf_parser()
def summarizer():
    prompt_text = """
    You are an assistant tasked with summarizing tables and text.
    Give a concise summary of the table or text.

    Respond only with the summary, no additionnal comment.
    Do not start your message by saying "Here is a summary" or anything like that.
    Just give the summary as it is.

    Table or text chunk: {element}

    """
    sum_prompt = ChatPromptTemplate.from_template(prompt_text)

    # Summary chain
    model = ChatGroq(temperature=0.5, model="llama-3.1-8b-instant")
    summarize_chain = {"element": lambda x: x} | sum_prompt | model | StrOutputParser()

    def sequential_summarize_with_delay(items, delay_seconds=2):
        summaries = []
        for i, item in enumerate(items):
            try:
                print(f"Processing item {i+1}/{len(items)}")
                summary = summarize_chain.invoke(item)
                summaries.append(summary)
                
                # Add delay between requests (except for the last one)
                if i < len(items) - 1:
                    time.sleep(delay_seconds)
                    
            except Exception as e:
                print(f"Error processing item {i+1}: {e}")
                # If rate limited, wait longer
                if "rate_limit" in str(e).lower() or "429" in str(e):
                    print("Rate limit hit, waiting 15 seconds...")
                    time.sleep(15)
                    # Retry the same item
                    try:
                        summary = summarize_chain.invoke(item)
                        summaries.append(summary)
                    except Exception as retry_e:
                        print(f"Retry failed: {retry_e}")
                        summaries.append(f"Failed to summarize item {i+1}")
                else:
                    summaries.append(f"Failed to summarize item {i+1}")
        
        return summaries

    text_summaries = sequential_summarize_with_delay(texts, delay_seconds=2)
    print("TEXT summary done.............")
    tables_html = [table.metadata.text_as_html for table in tables]
    table_summaries = summarize_chain.batch(tables_html, {"max_concurrency": 3})
    print("TABLE SUMMARY DONE............")

    prompt_template = """Describe the image in detail. For context,
                    the image is part of a research paper explaining the transformers
                    architecture. Be specific about graphs, such as bar plots."""
    messages = [
        (
            "user",
            [
                {"type": "text", "text": prompt_template},
                {
                    "type": "image_url",
                    "image_url": {"url": "data:image/jpeg;base64,{image}"},
                },
            ],
        )
    ]

    prompt = ChatPromptTemplate.from_messages(messages)

    chain = prompt | ChatOpenAI(model="gpt-4o-mini") | StrOutputParser()


    image_summaries = chain.batch(images)
    return text_summaries, table_summaries, image_summaries
    