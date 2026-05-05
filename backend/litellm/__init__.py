class Usage:
    prompt_tokens = 0
    completion_tokens = 0

class Message:
    content = ""

class Choice:
    message = Message()

class Response:
    choices = [Choice()]
    usage = Usage()

async def acompletion(*args, **kwargs):
    return Response()
