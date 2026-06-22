import os
import shutil


def clear_old_data():

    folders = [
        "uploads",
        "generated",
        "vector_db"
    ]

    for folder in folders:

        if os.path.exists(
            folder
        ):
            shutil.rmtree(
                folder
            )

        os.makedirs(
            folder,
            exist_ok=True
        )

    print(
        "Old data deleted 🔥"
    )