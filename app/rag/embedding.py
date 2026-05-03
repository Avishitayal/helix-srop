import hashlib


def generate_fake_embedding(
    text: str,
) -> list[float]:

    hash_object = hashlib.md5(
        text.encode()
    )

    hash_digest = hash_object.hexdigest()

    embedding = [
        float(ord(char)) / 100
        for char in hash_digest[:32]
    ]

    return embedding