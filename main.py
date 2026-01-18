import time
import threading
from my_sync_context import MySyncContext

def main():
    ctx = MySyncContext(worker_count=4)

    def task():
        print(
            f"Task executed on thread "
            f"{threading.get_ident()}"
        )

        ctx.post(
            lambda: print(
                f"Nested task on thread "
                f"{threading.get_ident()}"
            )
        )

    for _ in range(10):
        ctx.post(task)

    time.sleep(2)

    ctx.shutdown()
    print("Finished")

if __name__ == "__main__":
    main()
