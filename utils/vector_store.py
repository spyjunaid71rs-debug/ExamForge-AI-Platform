from sentence_transformers import (
    SentenceTransformer
)

import faiss
import numpy as np
import pickle
import os


embedding_model = (
    SentenceTransformer(
        "all-MiniLM-L6-v2"
    )
)


def create_vector_store(
    all_chunks
):

    all_texts = []
    all_metadata = []

    # collect chunks
    for chunk in all_chunks:

        all_texts.append(
            chunk["text"]
        )

        all_metadata.append({
            "module":
            chunk["module"],

            "chunk_id":
            chunk["chunk_id"]
        })

    print(
        "Total chunks:",
        len(all_texts)
    )

    # create embeddings
    embeddings = (
        embedding_model.encode(
            all_texts,
            show_progress_bar=True
        )
    )

    embeddings = np.array(
        embeddings,
        dtype=np.float32
    )

    # create FAISS index
    dimension = (
        embeddings.shape[1]
    )

    index = (
        faiss.IndexFlatL2(
            dimension
        )
    )

    index.add(
        embeddings
    )

    print(
        "FAISS database created 🔥"
    )

    os.makedirs(
        "vector_db",
        exist_ok=True
    )

    # save faiss
    faiss.write_index(
        index,
        "vector_db/faiss_index.bin"
    )

    # save metadata
    with open(
        "vector_db/metadata.pkl",
        "wb"
    ) as f:

        pickle.dump(
            all_metadata,
            f
        )

    # save texts
    with open(
        "vector_db/texts.pkl",
        "wb"
    ) as f:

        pickle.dump(
            all_texts,
            f
        )

    print(
        "Everything saved successfully 😎"
    )

    return len(
        all_texts
    )