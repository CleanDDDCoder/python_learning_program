from queue import Empty


def drain_queue(queue):
    items = []
    while True:
        try:
            items.append(queue.get_nowait())
        except Empty:
            return items


def mark_all_done(queue):
    count = 0
    while True:
        try:
            queue.get_nowait()
        except Empty:
            return count
        queue.task_done()
        count += 1
