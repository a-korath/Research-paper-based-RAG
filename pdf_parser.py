# pdf parser 
from dotenv import load_dotenv
from unstructured.partition.pdf import partition_pdf
from IPython.display import Image as IPImage, display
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
os.environ["LANGCHAIN_TRACING_V2"] = "true"
load_dotenv()

# Set device for any GPU operations
device = "mps" if torch.backends.mps.is_available() else "cpu"
print(f"Using device: {device}")

def pdf_parser():
    pdf_path = Path("/Users/arjunkorath/Projects/RP_RAG/raw_data/attention.pdf")

    elements = partition_pdf(
        filename=pdf_path,
        infer_table_structure=True,
        languages=['eng'],
        strategy="hi_res",  
        extract_image_block_types=["Image"],
        skip_infer_table_types=False,
        extract_image_block_to_payload=True,
        chunking_strategy="by_title",
        max_characters=10000,
        combine_text_under_n_chars=2000,
        new_after_n_chars=6000
    )

    def get_img_base64(elements):
        img_64 = []
        for el in elements:
            if "CompositeElement" in str(type(el)):
                el_metadata = el.metadata.orig_elements
                for e in el_metadata:
                    if "Image" in str(type(e)):
                        img_64.append(e.metadata.image_base64)
        return img_64
    tables = []
    texts = []
    images = get_img_base64(elements=elements)

    for el in elements:
        if "Table" in str(type(el)):
            tables.append(el)
        if "CompositeElement" in str(type(el)):
            texts.append(el)

    return texts, tables, images
