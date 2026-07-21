from googleapiclient.discovery import build


def get_classroom_service(credentials):
    return build(
        "classroom",
        "v1",
        credentials=credentials,
        cache_discovery=False,
    )