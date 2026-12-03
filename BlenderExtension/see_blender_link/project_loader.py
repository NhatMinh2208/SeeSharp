
import sys
import importlib
import os
import pkgutil
from .core.dispatcher import dispatcher

class ProjectLoader:
    def __init__(self, dispatcher):
        self.dispatcher = dispatcher
        self._registered_handlers = []
        self._project_modules = []
        self._project_path = None

    @property
    def is_loaded(self):
        return self._project_path is not None

    def load(self, project_path: str):

        if self.is_loaded:
            self.unload()

        project_path = os.path.abspath(
            os.path.expanduser(project_path)
        )

        handlers_path = os.path.join(
            project_path, "blender_handlers"
        )

        if not os.path.isdir(handlers_path):
            raise FileNotFoundError(
                f"Handlers directory not found: {handlers_path}"
            )

        if project_path not in sys.path:
            sys.path.insert(0, project_path)

        importlib.invalidate_caches()

        registered = []
        imported_modules = []

        try:
            # Import the handlers package
            handlers_package = importlib.import_module("blender_handlers")
            imported_modules.append("blender_handlers")

            # Discover all Python modules inside handlers/
            for _, module_name, _ in pkgutil.iter_modules(
                handlers_package.__path__
            ):

                full_name = f"blender_handlers.{module_name}"

                module = importlib.import_module(full_name)
                imported_modules.append(full_name)

                # Discover handle_* functions
                for attr_name in dir(module):

                    if not attr_name.startswith("handle_"):
                        continue

                    handler = getattr(module, attr_name)

                    if not callable(handler):
                        continue

                    command_name = attr_name.removeprefix("handle_")

                    self.dispatcher.register(
                        command_name, handler
                    )

                    registered.append((command_name, handler))

            self._registered_handlers = registered
            self._project_modules = imported_modules
            self._project_path = project_path

            print(
                f"[SeeSharp] Loaded {len(registered)} handlers "
                f"from {project_path}"
            )

        except Exception:
            # Roll back partially registered handlers
            for command, handler in registered:
                self.dispatcher.unregister(command, handler)

            for name in reversed(imported_modules):
                sys.modules.pop(name, None)

            if project_path in sys.path:
                sys.path.remove(project_path)

            raise

    def unload(self):

        if not self.is_loaded:
            return

        # Remove project handlers from dispatcher
        for command, handler in self._registered_handlers:
            self.dispatcher.unregister(command, handler)

        # Remove imported project modules
        for name in reversed(self._project_modules):
            sys.modules.pop(name, None)

        # Remove project path
        if self._project_path in sys.path:
            sys.path.remove(self._project_path)

        print("[SeeSharp] Project unloaded")

        self._registered_handlers = []
        self._project_modules = []
        self._project_path = None


# Shared loader instance
project_loader = ProjectLoader(dispatcher)
