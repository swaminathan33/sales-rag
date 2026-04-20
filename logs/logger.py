import logging

def log(error):
    logging.basicConfig(
        filename='C:/Users/admin/Desktop/Newfolder/Python/Agentic-Ai/projects/sales-rag/logs/app.log',
        encoding='utf-8',
        filemode='a',
        format='{asctime} -{levelname} - {message}',
        style='{',
        datefmt='%Y-%m-%d %H:%M'
    )

    logging.warning(error)