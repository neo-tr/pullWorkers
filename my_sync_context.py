import threading
import queue

class MySyncContext:
    def __init__(self, worker_count=4):
        self._queue = queue.Queue()
        self._stop_event = threading.Event()
        self._threads = []

        for i in range(worker_count):
            t = threading.Thread(
                target=self._thread_body,
                args=(i,),
                daemon=True
            )
            t.start()
            self._threads.append(t)

    def post(self, callback):
        self._queue.put(callback)

    def send(self, callback):
        completed = threading.Event()

        def wrapper():
            try:
                callback()
            finally:
                completed.set()

        self._queue.put(wrapper)
        completed.wait()

    def shutdown(self):
        self._stop_event.set()
        for _ in self._threads:
            self._queue.put(None)

        for t in self._threads:
            t.join()

    def _thread_body(self, worker_index):
        print(
            f"Started new thread: "
            f"#{threading.get_ident()} (worker {worker_index})"
        )

        while not self._stop_event.is_set():
            task = self._queue.get()

            if task is None:
                break

            task()
            self._queue.task_done()
