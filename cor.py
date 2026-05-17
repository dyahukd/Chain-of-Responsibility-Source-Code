class Handler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, level):
        pass


class Chatbot(Handler):
    def handle(self, level):
        if level == 1:
            print("Chatbot handled request")
        elif self.next_handler:
            self.next_handler.handle(level)


class CustomerService(Handler):
    def handle(self, level):
        if level == 2:
            print("Customer Service handled request")
        elif self.next_handler:
            self.next_handler.handle(level)


class Supervisor(Handler):
    def handle(self, level):
        print("Supervisor handled request")


supervisor = Supervisor()
cs = CustomerService(supervisor)
chatbot = Chatbot(cs)

chatbot.handle(3)