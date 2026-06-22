from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


def create_chunks(
    text,
    module_name
):

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=1500,
            chunk_overlap=0
        )
    )

    chunks = splitter.split_text(
        text
    )

    module_chunks = []

    for idx, chunk in enumerate(
        chunks
    ):

        module_chunks.append({
            "chunk_id": idx,
            "module": module_name,
            "text": chunk
        })

    return module_chunks