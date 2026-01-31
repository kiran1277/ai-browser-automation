import base64

class BrowserExecutor:
    def __init__(self, manager):
        self.page = manager.new_page()

    def execute(self, cmd):
        action = cmd.action
        args = cmd.args or {}

        if action == "navigate":
            self.page.goto(args["url"])
            return {"success": True, "data": self.page.url}

        if action == "click":
            self.page.click(args["selector"])
            return {"success": True, "data": "clicked"}

        if action == "type":
            self.page.fill(args["selector"], args["text"])
            return {"success": True, "data": "typed"}

        if action == "evaluate":
            result = self.page.evaluate(args["script"])
            return {"success": True, "data": result}

        if action == "screenshot":
            img = self.page.screenshot()
            return {
                "success": True,
                "data": base64.b64encode(img).decode()
            }

        raise ValueError(f"Unknown action: {action}")
