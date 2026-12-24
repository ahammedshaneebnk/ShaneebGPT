from langgraph.checkpoint.sqlite import SqliteSaver

import sqlite3

conn = sqlite3.connect("checkpoints.sqlite", check_same_thread=False)

sqlite_checkpointer = SqliteSaver(conn)

def get_sqlite_thread_ids(check_pointer):
    thread_ids = []
    for checkpoint in check_pointer.list(None):
        thread_id = checkpoint.config["configurable"]["thread_id"]
        if thread_id not in thread_ids:
            thread_ids.append(thread_id)
    return thread_ids