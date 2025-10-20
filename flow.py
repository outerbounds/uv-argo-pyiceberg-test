from metaflow import FlowSpec, step, kubernetes, current, Task


class TestUVPyIce(FlowSpec):

    @kubernetes
    @step
    def start(self):
        import pyiceberg
        from pyiceberg.catalog import load_catalog

        print("Hello from uv-pyice-test! Using PyIceberg version: ", pyiceberg.__version__)
        self.start_task_pathspec = current.pathspec
        self.next(self.end)

    @step
    def end(self):
        t = Task(self.start_task_pathspec)
        assert "Hello from uv-pyice-test!" in t.stdout, "Something went wrong."

if __name__ == "__main__":
    TestUVPyIce()