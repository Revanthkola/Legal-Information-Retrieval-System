from semantic_search import search_ipc

def get_response(user_query):

    result = search_ipc(user_query)

    response = f"""
Section: {result['section']}

Offense:
{result['offense']}

Description:
{result['description']}

Punishment:
{result['punishment']}
"""

    return response