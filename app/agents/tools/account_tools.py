def get_recent_builds(
    user_id: str,
    limit: int = 3,
):
    """
    Mock recent builds.
    """

    return [
        {
            "build_id": "build_101",
            "status": "failed",
        },
        {
            "build_id": "build_102",
            "status": "success",
        },
        {
            "build_id": "build_103",
            "status": "failed",
        },
    ][:limit]


def get_account_status(
    user_id: str,
):
    """
    Mock account status.
    """

    return {
        "user_id": user_id,
        "plan": "pro",
        "status": "active",
    }